import 'dart:convert';

/// Where the "download for offline" job currently is.
enum DlPhase {
  idle,
  preparing,
  downloading,
  completed,
  partial,
  failed,
  cancelled,
}

/// Why a download failed outright.
enum DlError { sitemap, empty, stalled, script }

class DlState {
  const DlState({
    this.phase = DlPhase.idle,
    this.done = 0,
    this.total = 0,
    this.failedPages = 0,
    this.failedFiles = 0,
    this.bytes = 0,
    this.error,
  });

  final DlPhase phase;

  /// Pages handled so far (saved or failed).
  final int done;
  final int total;
  final int failedPages;
  final int failedFiles;
  final int bytes;
  final DlError? error;

  bool get active => phase == DlPhase.preparing || phase == DlPhase.downloading;

  int get savedPages => (done - failedPages).clamp(0, total);

  double get megabytes => bytes / (1024 * 1024);

  static const preparing = DlState(phase: DlPhase.preparing);

  DlState copyWith({
    DlPhase? phase,
    int? done,
    int? total,
    int? failedPages,
    int? failedFiles,
    int? bytes,
    DlError? error,
  }) => DlState(
    phase: phase ?? this.phase,
    done: done ?? this.done,
    total: total ?? this.total,
    failedPages: failedPages ?? this.failedPages,
    failedFiles: failedFiles ?? this.failedFiles,
    bytes: bytes ?? this.bytes,
    error: error ?? this.error,
  );

  /// The state after the download stopped without the script reporting back.
  DlState stalled() => active
      ? copyWith(
          phase: savedPages > 0 ? DlPhase.partial : DlPhase.failed,
          error: DlError.stalled,
        )
      : this;

  DlState scriptFailed() =>
      copyWith(phase: DlPhase.failed, error: DlError.script);

  /// Applies one JSON message from the download script. Unknown or broken
  /// messages leave the state unchanged.
  DlState apply(String raw) {
    final Map<String, dynamic> m;
    try {
      final decoded = jsonDecode(raw);
      if (decoded is! Map<String, dynamic>) return this;
      m = decoded;
    } catch (_) {
      return this;
    }
    int n(String key) => (m[key] as num?)?.toInt() ?? 0;

    switch (m['t']) {
      case 'total':
        final total = n('n');
        if (total <= 0) {
          return copyWith(phase: DlPhase.failed, error: DlError.empty);
        }
        return copyWith(phase: DlPhase.downloading, total: total);
      case 'progress':
        return copyWith(
          phase: DlPhase.downloading,
          done: n('done'),
          total: n('total'),
          failedPages: n('fp'),
          failedFiles: n('fr'),
          bytes: n('bytes'),
        );
      case 'error':
        return copyWith(
          phase: DlPhase.failed,
          error: m['msg'] == 'sitemap' ? DlError.sitemap : DlError.script,
        );
      case 'end':
        final end = copyWith(
          done: n('done'),
          total: n('total'),
          failedPages: n('fp'),
          failedFiles: n('fr'),
          bytes: n('bytes'),
        );
        if (m['cancelled'] == true) {
          return end.copyWith(phase: DlPhase.cancelled);
        }
        if (end.total <= 0) {
          return end.copyWith(phase: DlPhase.failed, error: DlError.empty);
        }
        if (end.savedPages == 0) return end.copyWith(phase: DlPhase.failed);
        final clean =
            end.done >= end.total &&
            end.failedPages == 0 &&
            end.failedFiles == 0;
        return end.copyWith(phase: clean ? DlPhase.completed : DlPhase.partial);
    }
    return this;
  }
}

/// JavaScript that downloads the documentation inside the WebView, so the
/// site's own service worker stores every response. It reports back through
/// the `DownloadProgress` channel with JSON messages tagged with [id]; when
/// `window.__dlId` stops matching [id] the job quietly stops (that is how a
/// download is cancelled or replaced by a retry).
String offlineScript({required int id, required bool english}) =>
    'window.__dlId = $id; window.__dlEn = $english;\n$_offlineJs';

const _offlineJs = r'''
(async () => {
  const id = window.__dlId;
  const english = window.__dlEn === true;
  const alive = () => window.__dlId === id;
  const send = (o) => {
    if (alive()) DownloadProgress.postMessage(JSON.stringify({id, ...o}));
  };
  let done = 0, total = 0, fp = 0, fr = 0, bytes = 0, finished = false;
  const snap = () => ({done, total, fp, fr, bytes});

  // Fetches a URL completely (body included). Network errors, timeouts and
  // 5xx are retried once; 4xx fail immediately.
  async function get(url) {
    let last;
    for (let attempt = 0; attempt < 2 && alive(); attempt++) {
      const ctl = new AbortController();
      const timer = setTimeout(() => ctl.abort(), 30000);
      try {
        const r = await fetch(url, {signal: ctl.signal});
        if (!r.ok) {
          const e = new Error('http ' + r.status);
          e.fatal = r.status < 500;
          throw e;
        }
        const buf = await r.arrayBuffer();
        bytes += buf.byteLength;
        return buf;
      } catch (e) {
        last = e;
        if (e.fatal) break;
      } finally {
        clearTimeout(timer);
      }
    }
    throw last || new Error('cancelled');
  }

  try {
    let xml;
    try {
      xml = new TextDecoder().decode(await get('/sitemap.xml'));
    } catch (_) {
      send({t: 'error', msg: 'sitemap'});
      return;
    }
    const urls = [...new Set(
      [...xml.matchAll(/<loc>\s*([^<\s]+)\s*<\/loc>/g)].map(m => m[1])
        .filter(u => { try { return new URL(u).origin === location.origin; }
                       catch (_) { return false; } })
        .filter(u => new URL(u).pathname.startsWith('/en/') === english)
    )];
    const limit = window.__dlLimit > 0 ? window.__dlLimit : urls.length;
    urls.length = Math.min(urls.length, limit);
    total = urls.length;
    send({t: 'total', n: total});
    if (total === 0) return;

    const seen = new Set();
    for (const u of urls) {
      if (!alive()) return;
      try {
        const html = new TextDecoder().decode(await get(u));
        const doc = new DOMParser().parseFromString(html, 'text/html');
        const files = new Set();
        doc.querySelectorAll(
          'img[src], script[src], link[href][rel~="stylesheet"], ' +
          'link[href][rel~="icon"], link[href][rel~="preload"], ' +
          'link[href][rel~="modulepreload"], link[href][rel~="manifest"]'
        ).forEach(e => {
          try {
            const a = new URL(e.getAttribute('src') || e.getAttribute('href'), u);
            if (a.origin === location.origin && !seen.has(a.href)) {
              seen.add(a.href);
              files.add(a.href);
            }
          } catch (_) {}
        });
        await Promise.all([...files].map(f => get(f).catch(() => { fr++; })));
      } catch (_) {
        if (!alive()) return;
        fp++;
      }
      done++;
      send({t: 'progress', ...snap()});
    }
    finished = true;
    send({t: 'end', ...snap()});
  } catch (_) {
    if (!finished) send({t: 'error', msg: 'script'});
  }
})();
''';
