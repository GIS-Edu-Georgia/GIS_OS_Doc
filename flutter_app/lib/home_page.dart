import 'package:connectivity_plus/connectivity_plus.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:share_plus/share_plus.dart';
import 'package:url_launcher/url_launcher.dart';
import 'package:webview_flutter/webview_flutter.dart';
import 'package:webview_flutter_android/webview_flutter_android.dart';

import 'l10n.dart';
import 'search.dart';
import 'storage.dart';

const primaryUrl = 'https://osdoc.qgis.ge/';
const offlineAsset = 'assets/offline.html';

class HomePage extends StatefulWidget {
  const HomePage({super.key});

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  late final WebViewController _controller;
  final _bookmarks = BookmarkStore();
  final _settings = SettingsStore();
  final _history = HistoryStore();
  int _progress = 0;
  bool _loading = true;
  final ValueNotifier<({int done, int total, bool finished})> _dl =
      ValueNotifier((done: 0, total: 0, finished: false));

  // Visits every page listed in the sitemap, plus the images/styles/scripts
  // each page uses. The site's service worker stores every response, which
  // makes the whole documentation readable offline.
  static String get _prefetchScript =>
      _prefetchTemplate.replaceAll('__EN__', S.isEn ? 'true' : 'false');

  static const _prefetchTemplate = r'''
(async () => {
  window.__cancelDl = false;
  const sm = await (await fetch('/sitemap.xml')).text();
  const urls = [...sm.matchAll(/<loc>([^<]+)/g)]
    .map(m => m[1]).filter(u => new URL(u).origin === location.origin)
    .filter(u => new URL(u).pathname.startsWith('/en/') === __EN__);
  let done = 0;
  DownloadProgress.postMessage(done + '/' + urls.length);
  for (const u of urls) {
    if (window.__cancelDl) return;
    try {
      const html = await (await fetch(u)).text();
      const doc = new DOMParser().parseFromString(html, 'text/html');
      const res = new Set();
      doc.querySelectorAll('img[src],script[src],link[href]').forEach(e => {
        const v = e.getAttribute('src') || e.getAttribute('href');
        try {
          const a = new URL(v, u);
          if (a.origin === location.origin) res.add(a.href);
        } catch (_) {}
      });
      await Promise.all([...res].map(x => fetch(x).catch(() => {})));
    } catch (_) {}
    done++;
    DownloadProgress.postMessage(done + '/' + urls.length);
  }
})();
''';

  @override
  void initState() {
    super.initState();
    _controller = WebViewController()
      ..setJavaScriptMode(JavaScriptMode.unrestricted)
      ..addJavaScriptChannel(
        'DownloadProgress',
        onMessageReceived: (m) {
          final parts = m.message.split('/');
          if (parts.length != 2) return;
          final done = int.tryParse(parts[0]) ?? 0;
          final total = int.tryParse(parts[1]) ?? 0;
          _dl.value = (
            done: done,
            total: total,
            finished: total > 0 && done >= total,
          );
        },
      )
      ..setNavigationDelegate(
        NavigationDelegate(
          onProgress: (p) => setState(() => _progress = p),
          onPageStarted: (_) => setState(() => _loading = true),
          onPageFinished: (url) {
            setState(() => _loading = false);
            _rememberPage(url);
          },
          onNavigationRequest: _onNavigation,
          onWebResourceError: (error) async {
            if ((error.isForMainFrame ?? false) && !await _isOnline()) {
              _loadOffline();
            }
          },
          onSslAuthError: _onSslError,
        ),
      );
    _start();
  }

  Future<void> _start() async {
    final zoom = await _settings.fontZoom();
    final platform = _controller.platform;
    if (platform is AndroidWebViewController) {
      await platform.setTextZoom(zoom);
    }
    // Always try the site first: its service worker serves cached pages when
    // offline. The offline page is only a fallback when loading fails.
    await _controller.loadRequest(Uri.parse(await _startUrl()));
  }

  /// Opens the page the user was reading last, if it belongs to our site.
  Future<String> _startUrl() async {
    final last = await _settings.lastUrl();
    final uri = last == null ? null : Uri.tryParse(last);
    if (uri != null && uri.scheme == 'https' && uri.host == 'osdoc.qgis.ge') {
      return last!;
    }
    return S.isEn ? '${primaryUrl}en/' : primaryUrl;
  }

  Future<void> _rememberPage(String url) async {
    final uri = Uri.tryParse(url);
    if (uri != null && uri.scheme == 'https' && uri.host == 'osdoc.qgis.ge') {
      await _settings.setLastUrl(url);
      var title = (await _controller.getTitle())?.trim() ?? '';
      title = title.replaceAll(RegExp(r'\s*-\s*GIS OS Docs\s*$'), '');
      await _history.add(title.isEmpty ? url : title, url);
    }
  }

  Future<void> _openSearch() async {
    final url = await Navigator.push<String>(
      context,
      MaterialPageRoute(builder: (_) => const SearchPage()),
    );
    if (url != null) await _controller.loadRequest(Uri.parse(url));
  }

  Future<void> _showHistory() async {
    final list = await _history.all();
    if (!mounted) return;
    if (list.isEmpty) {
      _toast(S.t('ისტორია ცარიელია', 'History is empty'));
      return;
    }
    await showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      builder: (ctx) => _BookmarksSheet(
        heading: S.t('ისტორია', 'History'),
        searchHint: S.t('ძიება ისტორიაში', 'Search history'),
        bookmarks: list,
        onOpen: (b) {
          Navigator.pop(ctx);
          _controller.loadRequest(Uri.parse(b.url));
        },
        onDelete: (b) => _history.remove(b.url),
      ),
    );
  }

  Future<void> _loadOffline() => _controller.loadFlutterAsset(offlineAsset);

  Future<bool> _isOnline() async {
    final result = await Connectivity().checkConnectivity();
    return !result.contains(ConnectivityResult.none);
  }

  Future<NavigationDecision> _onNavigation(NavigationRequest request) async {
    final uri = Uri.tryParse(request.url);
    if (uri == null) return NavigationDecision.navigate;

    // The offline page signals "retry" with a custom scheme.
    if (uri.scheme == 'app' && uri.host == 'retry') {
      if (await _isOnline()) {
        _controller.loadRequest(Uri.parse(await _startUrl()));
      } else {
        _toast(S.t('კავშირი არ არის', 'No connection'));
      }
      return NavigationDecision.prevent;
    }

    // Embedded content (e.g. video frames) stays inside the page.
    if (!request.isMainFrame ||
        {'file', 'about', 'data', 'blob'}.contains(uri.scheme)) {
      return NavigationDecision.navigate;
    }
    final isWeb = uri.scheme == 'http' || uri.scheme == 'https';
    if (isWeb && uri.host == Uri.parse(primaryUrl).host) {
      return NavigationDecision.navigate;
    }

    // Everything else (other websites such as social networks, mailto:, tel:)
    // opens in the browser or the matching app, never inside our WebView.
    _openExternally(uri);
    return NavigationDecision.prevent;
  }

  Future<void> _openExternally(Uri uri) async {
    var opened = false;
    try {
      opened = await launchUrl(uri, mode: LaunchMode.externalApplication);
    } catch (_) {}
    if (!opened) _toast(S.t('ბმული ვერ გაიხსნა', 'Could not open the link'));
  }

  Future<void> _onSslError(SslAuthError error) async {
    if (!mounted) {
      await error.cancel();
      return;
    }
    final proceed = await showDialog<bool>(
      context: context,
      barrierDismissible: false,
      builder: (ctx) => AlertDialog(
        title: Text(S.t('უსაფრთხოების შეცდომა', 'Security error')),
        content: Text(
          S.t(
            'ვებ-გვერდის სერტიფიკატი არასანდოა. გსურთ მაინც გაგრძელება?',
            'The website certificate is not trusted. Continue anyway?',
          ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(ctx, false),
            child: Text(S.t('გაუქმება', 'Cancel')),
          ),
          TextButton(
            onPressed: () => Navigator.pop(ctx, true),
            child: Text(S.t('გაგრძელება', 'Continue')),
          ),
        ],
      ),
    );
    if (proceed == true) {
      await error.proceed();
    } else {
      await error.cancel();
    }
  }

  void _toast(String message) {
    if (!mounted) return;
    ScaffoldMessenger.of(context)
      ..hideCurrentSnackBar()
      ..showSnackBar(SnackBar(content: Text(message)));
  }

  Future<void> _share() async {
    final url = await _controller.currentUrl();
    if (url == null || url.startsWith('file:')) return;
    final title = await _controller.getTitle();
    await SharePlus.instance.share(
      ShareParams(
        text: url,
        subject: (title == null || title.isEmpty) ? 'GIS OS DOC' : title,
      ),
    );
  }

  Future<void> _addBookmark() async {
    final url = await _controller.currentUrl();
    if (url == null || url.startsWith('file:')) return;
    final title = await _controller.getTitle();
    await _bookmarks.add(
      (title == null || title.trim().isEmpty) ? url : title,
      url,
    );
    _toast(S.t('სანიშნე შენახულია', 'Bookmark saved'));
  }

  Future<void> _showBookmarks() async {
    final list = await _bookmarks.all();
    if (!mounted) return;
    if (list.isEmpty) {
      _toast(S.t('სანიშნეები არ გაქვთ', 'No bookmarks yet'));
      return;
    }
    await showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      builder: (ctx) => _BookmarksSheet(
        heading: S.t('სანიშნეები', 'Bookmarks'),
        searchHint: S.t('ძიება სანიშნეებში', 'Search bookmarks'),
        bookmarks: list,
        onOpen: (b) async {
          Navigator.pop(ctx);
          _controller.loadRequest(Uri.parse(b.url));
        },
        onDelete: (b) => _bookmarks.remove(b.title),
      ),
    );
  }

  Future<void> _showLanguage() async {
    final chosen = await showDialog<String>(
      context: context,
      builder: (ctx) => SimpleDialog(
        title: const Text('ენა / Language'),
        children: [
          for (final (code, label) in [('ka', 'ქართული'), ('en', 'English')])
            ListTile(
              title: Text(label),
              leading: Icon(
                S.lang == code
                    ? Icons.radio_button_checked
                    : Icons.radio_button_off,
              ),
              onTap: () => Navigator.pop(ctx, code),
            ),
        ],
      ),
    );
    if (chosen == null || chosen == S.lang) return;
    await _settings.setUiLang(chosen);
    setState(() => S.lang = chosen);
  }

  Future<void> _showFontSize() async {
    final labels = [
      S.t('პატარა (85%)', 'Small (85%)'),
      S.t('ნორმალური (100%)', 'Normal (100%)'),
      S.t('დიდი (115%)', 'Large (115%)'),
      S.t('ძალიან დიდი (130%)', 'Extra large (130%)'),
    ];
    final current = await _settings.fontZoom();
    if (!mounted) return;
    final chosen = await showDialog<int>(
      context: context,
      builder: (ctx) => SimpleDialog(
        title: Text(S.t('შრიფტის ზომა', 'Font size')),
        children: [
          for (var i = 0; i < labels.length; i++)
            ListTile(
              title: Text(labels[i]),
              leading: Icon(
                SettingsStore.fontSizes[i] == current
                    ? Icons.radio_button_checked
                    : Icons.radio_button_off,
              ),
              onTap: () => Navigator.pop(ctx, SettingsStore.fontSizes[i]),
            ),
        ],
      ),
    );
    if (chosen == null) return;
    final platform = _controller.platform;
    if (platform is AndroidWebViewController) {
      await platform.setTextZoom(chosen);
    }
    await _settings.setFontZoom(chosen);
  }

  Future<void> _downloadOffline() async {
    final current = await _controller.currentUrl();
    if (!await _isOnline()) {
      _toast(S.t('კავშირი არ არის', 'No connection'));
      return;
    }
    if (current == null || !current.startsWith(primaryUrl)) {
      _toast(
        S.t(
          'ჯერ გახსენით საიტის რომელიმე გვერდი',
          'Open any page of the site first',
        ),
      );
      return;
    }
    if (!mounted) return;
    final net = await Connectivity().checkConnectivity();
    final onWifi =
        net.contains(ConnectivityResult.wifi) ||
        net.contains(ConnectivityResult.ethernet);
    if (!mounted) return;
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(S.t('ოფლაინისთვის გადმოწერა', 'Download for offline')),
        content: Text(
          onWifi
              ? S.t(
                  'მთელი დოკუმენტაცია (დაახლოებით 150 MB) შეინახება ტელეფონზე, რომ ინტერნეტის გარეშეც წაიკითხოთ. გაგრძელება?',
                  'The whole documentation (about 150 MB) will be saved on your phone so you can read it without internet. Continue?',
                )
              : S.t(
                  'ახლა მობილური ინტერნეტი გიჩართიათ. გადმოწერას დაახლოებით 150 MB დასჭირდება. ჯობია Wi-Fi-ზე გააკეთოთ. მაინც გაგრძელება?',
                  'You are on mobile data. The download needs about 150 MB, so Wi-Fi is better. Continue anyway?',
                ),
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(ctx, false),
            child: Text(S.t('გაუქმება', 'Cancel')),
          ),
          TextButton(
            onPressed: () => Navigator.pop(ctx, true),
            child: Text(S.t('გადმოწერა', 'Download')),
          ),
        ],
      ),
    );
    if (ok != true || !mounted) return;
    _dl.value = (done: 0, total: 0, finished: false);
    await _controller.runJavaScript(_prefetchScript);
    if (!mounted) return;
    await showDialog<void>(
      context: context,
      barrierDismissible: false,
      builder: (ctx) => ValueListenableBuilder(
        valueListenable: _dl,
        builder: (_, v, _) => AlertDialog(
          title: Text(S.t('ოფლაინისთვის გადმოწერა', 'Download for offline')),
          content: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              LinearProgressIndicator(
                value: v.total == 0 ? null : v.done / v.total,
              ),
              const SizedBox(height: 12),
              Text(
                v.finished
                    ? S.t(
                        'მზადაა! ყველა გვერდი ხელმისაწვდომია ოფლაინ.',
                        'Done! All pages are available offline.',
                      )
                    : v.total == 0
                    ? S.t('მზადდება...', 'Preparing...')
                    : S.t(
                        '${v.done} / ${v.total} გვერდი',
                        '${v.done} / ${v.total} pages',
                      ),
              ),
            ],
          ),
          actions: [
            TextButton(
              onPressed: () {
                if (!v.finished) {
                  _controller.runJavaScript('window.__cancelDl = true;');
                }
                Navigator.pop(ctx);
              },
              child: Text(
                v.finished ? S.t('დახურვა', 'Close') : S.t('შეწყვეტა', 'Stop'),
              ),
            ),
          ],
        ),
      ),
    );
  }

  Future<void> _reload() async {
    final current = await _controller.currentUrl();
    if (current == null || current.startsWith('file:')) {
      // We are on the offline fallback page: retry the real site.
      await _controller.loadRequest(Uri.parse(await _startUrl()));
    } else {
      await _controller.reload();
    }
  }

  Future<void> _onBack() async {
    if (await _controller.canGoBack()) {
      await _controller.goBack();
    } else {
      await SystemNavigator.pop();
    }
  }

  @override
  Widget build(BuildContext context) {
    return PopScope(
      canPop: false,
      onPopInvokedWithResult: (didPop, _) {
        if (!didPop) _onBack();
      },
      child: Scaffold(
        appBar: AppBar(
          title: const Text('GIS OS DOC'),
          actions: [
            IconButton(
              tooltip: S.t('ძიება', 'Search'),
              icon: const Icon(Icons.search),
              onPressed: _openSearch,
            ),
            IconButton(
              tooltip: S.t('განახლება', 'Refresh'),
              icon: const Icon(Icons.refresh),
              onPressed: _reload,
            ),
            PopupMenuButton<String>(
              onSelected: (value) {
                switch (value) {
                  case 'share':
                    _share();
                  case 'add':
                    _addBookmark();
                  case 'list':
                    _showBookmarks();
                  case 'history':
                    _showHistory();
                  case 'font':
                    _showFontSize();
                  case 'lang':
                    _showLanguage();
                  case 'offline':
                    _downloadOffline();
                }
              },
              itemBuilder: (_) => [
                PopupMenuItem(
                  value: 'share',
                  child: Text(S.t('გაზიარება', 'Share')),
                ),
                PopupMenuItem(
                  value: 'add',
                  child: Text(S.t('სანიშნეს დამატება', 'Add bookmark')),
                ),
                PopupMenuItem(
                  value: 'list',
                  child: Text(S.t('სანიშნეები', 'Bookmarks')),
                ),
                PopupMenuItem(
                  value: 'history',
                  child: Text(S.t('ისტორია', 'History')),
                ),
                PopupMenuItem(
                  value: 'font',
                  child: Text(S.t('შრიფტის ზომა', 'Font size')),
                ),
                PopupMenuItem(
                  value: 'lang',
                  child: Text(S.t('ენა / Language', 'Language / ენა')),
                ),
                PopupMenuItem(
                  value: 'offline',
                  child: Text(
                    S.t('ოფლაინისთვის გადმოწერა', 'Download for offline'),
                  ),
                ),
              ],
            ),
          ],
          bottom: PreferredSize(
            preferredSize: const Size.fromHeight(3),
            child: _loading && _progress < 100
                ? LinearProgressIndicator(
                    value: _progress == 0 ? null : _progress / 100,
                  )
                : const SizedBox(height: 3),
          ),
        ),
        body: SafeArea(child: WebViewWidget(controller: _controller)),
      ),
    );
  }
}

class _BookmarksSheet extends StatefulWidget {
  const _BookmarksSheet({
    required this.heading,
    required this.searchHint,
    required this.bookmarks,
    required this.onOpen,
    required this.onDelete,
  });

  final String heading;
  final String searchHint;
  final List<Bookmark> bookmarks;
  final void Function(Bookmark) onOpen;
  final Future<void> Function(Bookmark) onDelete;

  @override
  State<_BookmarksSheet> createState() => _BookmarksSheetState();
}

class _BookmarksSheetState extends State<_BookmarksSheet> {
  late final List<Bookmark> _items = [...widget.bookmarks];
  String _query = '';

  @override
  Widget build(BuildContext context) {
    final q = _query.trim().toLowerCase();
    final shown = q.isEmpty
        ? _items
        : _items
              .where(
                (b) =>
                    b.title.toLowerCase().contains(q) ||
                    b.url.toLowerCase().contains(q),
              )
              .toList();
    return SafeArea(
      child: Padding(
        padding: EdgeInsets.only(
          bottom: MediaQuery.of(context).viewInsets.bottom,
        ),
        child: ConstrainedBox(
          constraints: BoxConstraints(
            maxHeight: MediaQuery.of(context).size.height * 0.7,
          ),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              Padding(
                padding: const EdgeInsets.all(16),
                child: Text(
                  widget.heading,
                  style: TextStyle(fontSize: 18, fontWeight: FontWeight.w600),
                ),
              ),
              if (_items.length > 5)
                Padding(
                  padding: const EdgeInsets.fromLTRB(16, 0, 16, 8),
                  child: TextField(
                    decoration: InputDecoration(
                      prefixIcon: const Icon(Icons.search),
                      hintText: widget.searchHint,
                      border: const OutlineInputBorder(),
                      isDense: true,
                    ),
                    onChanged: (v) => setState(() => _query = v),
                  ),
                ),
              Flexible(
                child: ListView.builder(
                  shrinkWrap: true,
                  itemCount: shown.length,
                  itemBuilder: (ctx, i) {
                    final b = shown[i];
                    return ListTile(
                      title: Text(
                        b.title,
                        maxLines: 2,
                        overflow: TextOverflow.ellipsis,
                      ),
                      subtitle: Text(
                        b.url,
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                      ),
                      onTap: () => widget.onOpen(b),
                      trailing: IconButton(
                        icon: const Icon(Icons.delete_outline),
                        onPressed: () async {
                          await widget.onDelete(b);
                          setState(() => _items.remove(b));
                          if (_items.isEmpty && ctx.mounted) Navigator.pop(ctx);
                        },
                      ),
                    );
                  },
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
