/// URL helpers shared by bookmarks, history, search and language switching.
library;

const siteHost = 'osdoc.qgis.ge';
const siteRoot = 'https://$siteHost/';

bool _isHttp(Uri u) => u.scheme == 'http' || u.scheme == 'https';

/// True for pages that belong to the documentation site itself.
bool isSiteUrl(String url) {
  final u = Uri.tryParse(url);
  return u != null && u.scheme == 'https' && u.host == siteHost;
}

/// A stable identifier for a page: lower-case scheme and host, no fragment,
/// no `index.html`, and a trailing slash on directory-style paths.
/// Two links to the same page always produce the same string.
String canonicalUrl(String url) {
  final trimmed = url.trim();
  final hash = trimmed.indexOf('#');
  final noFragment = hash < 0 ? trimmed : trimmed.substring(0, hash);
  final u = Uri.tryParse(noFragment);
  if (u == null || !_isHttp(u) || u.host.isEmpty) return noFragment;

  var path = u.path.replaceAll(RegExp(r'/{2,}'), '/');
  if (path.endsWith('/index.html')) {
    path = path.substring(0, path.length - 'index.html'.length);
  }
  if (path.isEmpty) path = '/';
  final last = path.substring(path.lastIndexOf('/') + 1);
  if (!path.endsWith('/') && !last.contains('.')) path = '$path/';

  // The site is HTTPS only; treat http:// links to it as the same page.
  final scheme = u.host == siteHost ? 'https' : u.scheme;
  final port = u.hasPort && u.port != (scheme == 'https' ? 443 : 80)
      ? ':${u.port}'
      : '';
  final query = u.hasQuery && u.query.isNotEmpty ? '?${u.query}' : '';
  return '$scheme://${u.host}$port$path$query';
}

/// 'en' for pages under /en/, 'ka' for other site pages, null elsewhere.
String? urlLang(String url) {
  if (!isSiteUrl(url)) return null;
  final path = Uri.parse(url).path;
  return path == '/en' || path.startsWith('/en/') ? 'en' : 'ka';
}

String languageHome(String lang) => lang == 'en' ? '${siteRoot}en/' : siteRoot;

/// The same page in [lang]. Georgian pages live at the site root, English
/// ones under `/en/`. Returns null for URLs outside the site. The query and
/// fragment are kept.
String? equivalentUrl(String url, String lang) {
  if (!isSiteUrl(url)) return null;
  final u = Uri.parse(url);
  final current = urlLang(url)!;
  if (current == lang) return url;
  var path = u.path;
  if (lang == 'en') {
    path = '/en${path.startsWith('/') ? path : '/$path'}';
  } else {
    path = path == '/en' ? '/' : path.substring(3);
    if (path.isEmpty) path = '/';
  }
  final query = u.hasQuery ? '?${u.query}' : '';
  final fragment = u.hasFragment ? '#${u.fragment}' : '';
  return '$siteRoot${path.substring(1)}$query$fragment';
}

/// Canonical page URLs listed in a sitemap.xml document.
Set<String> parseSitemap(String xml) => {
  for (final m in RegExp(r'<loc>\s*([^<\s]+)\s*</loc>').allMatches(xml))
    if (isSiteUrl(m.group(1)!)) canonicalUrl(m.group(1)!),
};
