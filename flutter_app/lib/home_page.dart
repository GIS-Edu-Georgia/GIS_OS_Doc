import 'dart:async';
import 'dart:convert';

import 'package:connectivity_plus/connectivity_plus.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:http/http.dart' as http;
import 'package:share_plus/share_plus.dart';
import 'package:url_launcher/url_launcher.dart';
import 'package:webview_flutter/webview_flutter.dart';
import 'package:webview_flutter_android/webview_flutter_android.dart';

import 'l10n.dart';
import 'offline_download.dart';
import 'search.dart';
import 'storage.dart';
import 'url_utils.dart';

const primaryUrl = siteRoot;
const offlineAsset = 'assets/offline.html';

/// Link schemes handed to the phone. Anything else (intent:, market:, ...)
/// is ignored so a page can not start arbitrary apps.
const _externalSchemes = {'http', 'https', 'mailto', 'tel', 'sms', 'geo'};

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
  final ValueNotifier<DlState> _dl = ValueNotifier(const DlState());
  int _dlId = 0;
  bool _dlEnglish = false;
  Timer? _dlWatchdog;
  String _errorMode = 'net';
  bool _sslDialogOpen = false;
  Set<String>? _sitemap;

  @override
  void initState() {
    super.initState();
    _controller = WebViewController()
      ..setJavaScriptMode(JavaScriptMode.unrestricted)
      ..addJavaScriptChannel(
        'DownloadProgress',
        onMessageReceived: (m) => _onDownloadMessage(m.message),
      )
      ..setNavigationDelegate(
        NavigationDelegate(
          onProgress: (p) {
            if (mounted) setState(() => _progress = p);
          },
          onPageStarted: (_) {
            if (mounted) setState(() => _loading = true);
          },
          onPageFinished: (url) {
            if (mounted) setState(() => _loading = false);
            if (url.startsWith('file:')) {
              // Our own error page: pick the matching message.
              _controller
                  .runJavaScript("setMode('$_errorMode')")
                  .catchError((_) {});
              return;
            }
            _rememberPage(url);
          },
          onNavigationRequest: _onNavigation,
          onWebResourceError: _onPageError,
          onSslAuthError: _onSslError,
        ),
      );
    _start();
  }

  @override
  void dispose() {
    _dlWatchdog?.cancel();
    _dl.dispose();
    super.dispose();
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

  /// Shows the local error page; [mode] is 'net' or 'ssl'.
  Future<void> _showErrorPage(String mode) {
    _errorMode = mode;
    return _controller.loadFlutterAsset(offlineAsset);
  }

  Future<void> _onPageError(WebResourceError error) async {
    if (!(error.isForMainFrame ?? false)) return;
    if ((error.url ?? '').startsWith('file:')) return;
    // A load replaced by a newer one is not a failure.
    if (error.description.contains('ERR_ABORTED')) return;
    final type = error.errorType;
    if (type == WebResourceErrorType.failedSslHandshake) {
      await _showErrorPage('ssl');
      return;
    }
    const connectionProblems = {
      WebResourceErrorType.hostLookup,
      WebResourceErrorType.connect,
      WebResourceErrorType.timeout,
      WebResourceErrorType.io,
      WebResourceErrorType.redirectLoop,
      WebResourceErrorType.tooManyRequests,
    };
    if (connectionProblems.contains(type) || !await _isOnline()) {
      await _showErrorPage('net');
    }
  }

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
    if (_externalSchemes.contains(uri.scheme)) _openExternally(uri);
    return NavigationDecision.prevent;
  }

  Future<void> _openExternally(Uri uri) async {
    var opened = false;
    try {
      opened = await launchUrl(uri, mode: LaunchMode.externalApplication);
    } catch (_) {}
    if (!opened) _toast(S.t('ბმული ვერ გაიხსნა', 'Could not open the link'));
  }

  /// An untrusted certificate always stops the load. There is no way to
  /// continue: the user is only told what happened.
  Future<void> _onSslError(SslAuthError error) async {
    await error.cancel();
    if (!mounted || _sslDialogOpen) return;
    _sslDialogOpen = true;
    try {
      await showDialog<void>(
        context: context,
        builder: (ctx) => AlertDialog(
          title: Text(S.t('უსაფრთხოების შეცდომა', 'Security error')),
          content: Text(
            S.t(
              'ვებ-გვერდის უსაფრთხოების სერტიფიკატი არასანდოა, ამიტომ გვერდი არ გაიხსნა და თქვენი მონაცემები დაცულია. შეამოწმეთ ტელეფონის თარიღი და დრო ან სცადეთ სხვა ქსელი.',
              'The website\'s security certificate is not trusted, so the page was not opened and your data stays protected. Check your phone\'s date and time or try another network.',
            ),
          ),
          actions: [
            TextButton(
              onPressed: () => Navigator.pop(ctx),
              child: const Text('OK'),
            ),
          ],
        ),
      );
    } finally {
      _sslDialogOpen = false;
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
        onDelete: (b) => _bookmarks.remove(b.url),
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
    await _syncWebViewLanguage();
  }

  Future<Set<String>?> _siteUrls() async {
    if (_sitemap != null) return _sitemap;
    try {
      final res = await http
          .get(Uri.parse('${siteRoot}sitemap.xml'))
          .timeout(const Duration(seconds: 10));
      if (res.statusCode == 200) {
        final urls = parseSitemap(utf8.decode(res.bodyBytes));
        if (urls.isNotEmpty) return _sitemap = urls;
      }
    } catch (_) {}
    return null;
  }

  /// Moves the WebView to the chosen language: the same page when the site
  /// has it, otherwise the home page of that language.
  Future<void> _syncWebViewLanguage() async {
    final current = await _controller.currentUrl();
    var target = languageHome(S.lang);
    if (current != null && isSiteUrl(current)) {
      if (urlLang(current) == S.lang) return;
      final equivalent = equivalentUrl(current, S.lang);
      final known = await _siteUrls();
      if (equivalent != null &&
          known != null &&
          known.contains(canonicalUrl(equivalent))) {
        target = equivalent;
      }
    }
    if (!mounted) return;
    await _controller.loadRequest(Uri.parse(target));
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

  void _onDownloadMessage(String raw) {
    try {
      final m = jsonDecode(raw);
      if (m is! Map || m['id'] != _dlId) return; // a stopped or replaced job
    } catch (_) {
      return;
    }
    _dl.value = _dl.value.apply(raw);
    _armWatchdog();
  }

  /// If the script goes silent (page reloaded, connection lost) the job must
  /// not stay "downloading" forever.
  void _armWatchdog() {
    _dlWatchdog?.cancel();
    if (!_dl.value.active) return;
    _dlWatchdog = Timer(const Duration(seconds: 120), () {
      if (!_dl.value.active) return;
      _controller.runJavaScript('window.__dlId = -1;').catchError((_) {});
      _dl.value = _dl.value.stalled();
    });
  }

  Future<void> _startDownload() async {
    _dlId++;
    _dl.value = DlState.preparing;
    _armWatchdog();
    try {
      await _controller.runJavaScript(
        offlineScript(id: _dlId, english: _dlEnglish),
      );
    } catch (_) {
      _dlWatchdog?.cancel();
      _dl.value = _dl.value.scriptFailed();
    }
  }

  void _stopDownload() {
    _dlWatchdog?.cancel();
    _controller.runJavaScript('window.__dlId = -1;').catchError((_) {});
    if (_dl.value.active) {
      _dl.value = _dl.value.copyWith(phase: DlPhase.cancelled);
    }
  }

  String _downloadMessage(DlState v) {
    final lang = S.t(
      _dlEnglish ? 'ინგლისური' : 'ქართული',
      _dlEnglish ? 'English' : 'Georgian',
    );
    switch (v.phase) {
      case DlPhase.idle:
      case DlPhase.preparing:
        return S.t('მზადდება...', 'Preparing...');
      case DlPhase.downloading:
        final problems = v.failedPages + v.failedFiles;
        return S.t(
              '${v.done} / ${v.total} გვერდი · ${v.megabytes.toStringAsFixed(0)} MB',
              '${v.done} / ${v.total} pages · ${v.megabytes.toStringAsFixed(0)} MB',
            ) +
            (problems == 0
                ? ''
                : '\n${S.t('ვერ ჩაიტვირთა: ${v.failedPages} გვერდი, ${v.failedFiles} ფაილი', 'Failed so far: ${v.failedPages} pages, ${v.failedFiles} files')}');
      case DlPhase.completed:
        return S.t(
          'მზადაა! $lang ვერსიის ${v.savedPages} გვერდი შენახულია ოფლაინ სამუშაოდ (${v.megabytes.toStringAsFixed(0)} MB).',
          'Done! ${v.savedPages} pages ($lang) are saved for offline reading (${v.megabytes.toStringAsFixed(0)} MB).',
        );
      case DlPhase.partial:
        return S.t(
          'ნაწილობრივ დასრულდა: ${v.savedPages} გვერდი ${v.total}-დან შენახულია. ვერ ჩაიტვირთა: ${v.failedPages} გვერდი, ${v.failedFiles} ფაილი. ზოგი გვერდი ოფლაინ შეიძლება არ გაიხსნას. სცადეთ ხელახლა.',
          'Partly done: ${v.savedPages} of ${v.total} pages saved. Failed: ${v.failedPages} pages, ${v.failedFiles} files. Some pages may not open offline. Please try again.',
        );
      case DlPhase.cancelled:
        return S.t(
          'შეწყდა. უკვე გადმოწერილი გვერდები ოფლაინ ხელმისაწვდომი რჩება.',
          'Stopped. Pages that were already downloaded stay available offline.',
        );
      case DlPhase.failed:
        return switch (v.error) {
          DlError.sitemap => S.t(
            'გვერდების სიის ჩატვირთვა ვერ მოხერხდა. შეამოწმეთ ინტერნეტი და სცადეთ ხელახლა.',
            'The list of pages could not be loaded. Check your internet and try again.',
          ),
          DlError.empty => S.t(
            'საიტმა გადმოსაწერი გვერდები არ დააბრუნა.',
            'The site returned no pages to download.',
          ),
          DlError.stalled => S.t(
            'გადმოწერა გაჩერდა. შეამოწმეთ ინტერნეტი და სცადეთ ხელახლა.',
            'The download stopped responding. Check your internet and try again.',
          ),
          DlError.script => S.t(
            'გადმოწერის დაწყება ვერ მოხერხდა. სცადეთ ხელახლა.',
            'The download could not be started. Please try again.',
          ),
          null => S.t(
            'ვერც ერთი გვერდი ვერ ჩაიტვირთა. შეამოწმეთ ინტერნეტი და სცადეთ ხელახლა.',
            'No page could be downloaded. Check your internet and try again.',
          ),
        };
    }
  }

  Future<void> _downloadOffline() async {
    final current = await _controller.currentUrl();
    if (!await _isOnline()) {
      _toast(S.t('კავშირი არ არის', 'No connection'));
      return;
    }
    if (current == null || !isSiteUrl(current)) {
      _toast(
        S.t(
          'ჯერ გახსენით საიტის რომელიმე გვერდი',
          'Open any page of the site first',
        ),
      );
      return;
    }
    // The language of the page being read decides which pages are saved.
    _dlEnglish = urlLang(current) == 'en';
    if (!mounted) return;
    final net = await Connectivity().checkConnectivity();
    final onWifi =
        net.contains(ConnectivityResult.wifi) ||
        net.contains(ConnectivityResult.ethernet);
    if (!mounted) return;
    final lang = S.t(
      _dlEnglish ? 'ინგლისური' : 'ქართული',
      _dlEnglish ? 'English' : 'Georgian',
    );
    final ok = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(S.t('ოფლაინისთვის გადმოწერა', 'Download for offline')),
        content: Text(
          onWifi
              ? S.t(
                  'დოკუმენტაცია ($lang ვერსია) შეინახება ტელეფონზე, რომ ინტერნეტის გარეშეც წაიკითხოთ. ზომა დაახლოებით 150 MB-მდეა (სავარაუდოა, რეალური ზომა გადმოწერისას გამოჩნდება). გაგრძელება?',
                  'The documentation ($lang version) will be saved on your phone so you can read it without internet. Size is roughly up to 150 MB (an estimate; the real amount is shown while downloading). Continue?',
                )
              : S.t(
                  'ახლა მობილური ინტერნეტი გიჩართიათ. გადმოწერას დაახლოებით 150 MB-მდე დასჭირდება (სავარაუდო ზომა), ჯობია Wi-Fi-ზე გააკეთოთ. მაინც გაგრძელება?',
                  'You are on mobile data. The download needs roughly up to 150 MB (an estimate), so Wi-Fi is better. Continue anyway?',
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
    unawaited(_startDownload());
    await showDialog<void>(
      context: context,
      barrierDismissible: false,
      builder: (ctx) => ValueListenableBuilder<DlState>(
        valueListenable: _dl,
        builder: (_, v, _) => AlertDialog(
          title: Text(S.t('ოფლაინისთვის გადმოწერა', 'Download for offline')),
          content: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              if (v.active) ...[
                LinearProgressIndicator(
                  value: v.total == 0 ? null : v.done / v.total,
                ),
                const SizedBox(height: 12),
              ],
              Text(_downloadMessage(v)),
            ],
          ),
          actions: [
            if (v.active)
              TextButton(
                onPressed: () {
                  _stopDownload();
                  Navigator.pop(ctx);
                },
                child: Text(S.t('შეწყვეტა', 'Stop')),
              )
            else ...[
              if (v.phase != DlPhase.completed)
                TextButton(
                  onPressed: _startDownload,
                  child: Text(S.t('ხელახლა ცდა', 'Try again')),
                ),
              TextButton(
                onPressed: () => Navigator.pop(ctx),
                child: Text(S.t('დახურვა', 'Close')),
              ),
            ],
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
