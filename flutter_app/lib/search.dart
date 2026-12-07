import 'dart:convert';
import 'dart:io';

import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'package:path_provider/path_provider.dart';

import 'l10n.dart';
import 'storage.dart';
import 'url_utils.dart';

const _indexUrl = '${siteRoot}search/search_index.json';

/// One searchable section of the documentation (a page or a heading in it).
class DocEntry {
  const DocEntry(this.url, this.title, this.pageTitle, this.text);
  final String url;
  final String title;
  final String pageTitle;
  final String text;

  /// True for a whole page, false for a heading inside a page.
  bool get isPage => !url.contains('#');
}

typedef SearchResult = ({DocEntry entry, String snippet});

final _tags = RegExp(r'<[^>]*>');
final _spaces = RegExp(r'\s+');

/// Turns the site's MkDocs `search_index.json` into searchable entries.
/// Throws a [FormatException] when the data is not a usable index.
List<DocEntry> parseSearchIndex(String raw) {
  final decoded = jsonDecode(raw);
  final docs = decoded is Map ? decoded['docs'] : null;
  if (docs is! List) throw const FormatException('no docs in index');
  final pageTitles = <String, String>{};
  for (final d in docs) {
    final loc = '${d['location'] ?? ''}';
    if (!loc.contains('#')) pageTitles[loc] = _clean('${d['title'] ?? ''}');
  }
  return [
    for (final d in docs)
      DocEntry(
        '$siteRoot${d['location'] ?? ''}',
        _clean('${d['title'] ?? ''}'),
        pageTitles['${d['location'] ?? ''}'.split('#').first] ?? '',
        _clean('${d['text'] ?? ''}'),
      ),
  ];
}

/// Removes HTML tags and common entities from index text.
String _clean(String html) => html
    .replaceAll(_tags, ' ')
    .replaceAll('&nbsp;', ' ')
    .replaceAll('&amp;', '&')
    .replaceAll('&lt;', '<')
    .replaceAll('&gt;', '>')
    .replaceAll('&quot;', '"')
    .replaceAll(_spaces, ' ')
    .trim();

List<DocEntry> _parseInIsolate(String raw) => parseSearchIndex(raw);

/// Downloads the site's MkDocs search index once and keeps a copy on the
/// phone, so search also works offline. Refreshed at most once a day.
class SearchIndex {
  SearchIndex._();
  static final instance = SearchIndex._();

  List<DocEntry>? _entries;
  DateTime? _loadedAt;

  Future<File> _file() async => File(
    '${(await getApplicationSupportDirectory()).path}/search_index.json',
  );

  Future<List<DocEntry>> load() async {
    final file = await _file();
    final exists = await file.exists();
    var stale = !exists;
    if (exists) {
      try {
        stale =
            DateTime.now().difference(await file.lastModified()) >
            const Duration(days: 1);
      } catch (_) {
        stale = true;
      }
    }
    final loadedAt = _loadedAt;
    if (_entries != null &&
        !stale &&
        loadedAt != null &&
        DateTime.now().difference(loadedAt) < const Duration(days: 1)) {
      return _entries!;
    }

    if (stale) {
      try {
        final res = await http
            .get(Uri.parse(_indexUrl))
            .timeout(const Duration(seconds: 30));
        if (res.statusCode == 200) {
          final body = utf8.decode(res.bodyBytes);
          // Check the download before it replaces the saved copy: a captive
          // portal page or a cut-off file must not destroy a working index.
          final parsed = await compute(_parseInIsolate, body);
          if (parsed.isNotEmpty) {
            await _save(file, body);
            _entries = parsed;
            _loadedAt = DateTime.now();
            return parsed;
          }
        }
      } catch (_) {
        // Offline or failed: fall back to the saved copy below.
      }
    }
    if (_entries != null) return _entries!;
    if (exists) {
      try {
        final parsed = await compute(
          _parseInIsolate,
          await file.readAsString(),
        );
        if (parsed.isNotEmpty) {
          _entries = parsed;
          _loadedAt = DateTime.now();
          return parsed;
        }
      } catch (_) {}
      // The saved copy is unreadable: remove it so the next try starts fresh.
      try {
        await file.delete();
      } catch (_) {}
    }
    throw const SocketException('no index');
  }

  static Future<void> _save(File file, String body) async {
    try {
      final tmp = File('${file.path}.tmp');
      await tmp.writeAsString(body, flush: true);
      await tmp.rename(file.path);
    } catch (_) {
      // Search still works from memory; it will download again next time.
    }
  }

  /// Words of a query, lower-cased and without duplicates.
  static List<String> tokens(String query) => {
    for (final t in query.trim().toLowerCase().split(_spaces))
      if (t.isNotEmpty) t,
  }.toList();

  /// Ranks [entries] for [query] in one language. Every word of the query must
  /// appear; title matches beat headings of a matching page, which beat
  /// body-text-only matches. At most 3 results come from one page.
  static List<SearchResult> search(
    List<DocEntry> entries,
    String query, {
    required bool english,
  }) {
    final q = query.trim().toLowerCase();
    if (q.length < 2) return const [];
    final words = tokens(q);
    final scored = <(int, DocEntry, String)>[];
    final seen = <String>{};

    for (final e in entries) {
      // The index holds both languages; English pages live under /en/.
      if (urlLang(e.url) != (english ? 'en' : 'ka')) continue;
      final title = e.title.toLowerCase();
      final pageTitle = e.isPage ? '' : e.pageTitle.toLowerCase();
      final text = e.text.toLowerCase();
      if (!words.every(
        (w) => title.contains(w) || pageTitle.contains(w) || text.contains(w),
      )) {
        continue;
      }

      var score = 0;
      if (title == q) {
        score += 1000;
      } else if (title.startsWith(q)) {
        score += 700;
      } else if (title.contains(q)) {
        score += 500;
      }
      score += 120 * words.where(title.contains).length;
      if (pageTitle.contains(q)) score += 60;
      score += 15 * words.where(pageTitle.contains).length;
      if (text.contains(q)) score += 40;
      score += 5 * words.where(text.contains).length;
      if (e.isPage) score += 25;

      // The same section can be listed twice in the index.
      if (!seen.add('${e.url}\u0000${e.title}')) continue;
      scored.add((score, e, _snippet(e.text, text, q, words)));
    }

    scored.sort((a, b) {
      final byScore = b.$1.compareTo(a.$1);
      if (byScore != 0) return byScore;
      final byLength = a.$2.title.length.compareTo(b.$2.title.length);
      return byLength != 0 ? byLength : a.$2.url.compareTo(b.$2.url);
    });

    final perPage = <String, int>{};
    final results = <SearchResult>[];
    for (final s in scored) {
      final page = canonicalUrl(s.$2.url);
      final count = perPage[page] ?? 0;
      if (count >= 3) continue;
      perPage[page] = count + 1;
      results.add((entry: s.$2, snippet: s.$3));
      if (results.length >= 100) break;
    }
    return results;
  }

  static String _snippet(
    String text,
    String lower,
    String phrase,
    List<String> words,
  ) {
    if (text.isEmpty) return '';
    var i = lower.indexOf(phrase);
    var len = phrase.length;
    if (i < 0) {
      for (final w in words) {
        final j = lower.indexOf(w);
        if (j >= 0 && (i < 0 || j < i)) {
          i = j;
          len = w.length;
        }
      }
    }
    if (i < 0 || lower.length != text.length) {
      return text.length > 120 ? '${text.substring(0, 120)}…' : text;
    }
    final start = (i - 40).clamp(0, text.length);
    final end = (i + len + 80).clamp(0, text.length);
    return '${start > 0 ? '…' : ''}${text.substring(start, end)}'
        '${end < text.length ? '…' : ''}';
  }
}

/// Character ranges of [text] that contain one of [words] (case-insensitive),
/// merged and in order. Empty when the text changes length when lower-cased.
List<(int, int)> highlightRanges(String text, List<String> words) {
  final lower = text.toLowerCase();
  if (lower.length != text.length) return const [];
  final ranges = <(int, int)>[];
  for (final w in words) {
    if (w.isEmpty) continue;
    var from = 0;
    while (true) {
      final i = lower.indexOf(w, from);
      if (i < 0) break;
      ranges.add((i, i + w.length));
      from = i + w.length;
    }
  }
  ranges.sort((a, b) => a.$1.compareTo(b.$1));
  final merged = <(int, int)>[];
  for (final r in ranges) {
    if (merged.isNotEmpty && r.$1 <= merged.last.$2) {
      if (r.$2 > merged.last.$2) {
        merged[merged.length - 1] = (merged.last.$1, r.$2);
      }
    } else {
      merged.add(r);
    }
  }
  return merged;
}

/// [text] with the matching [words] shown in bold.
TextSpan highlightSpan(String text, List<String> words) {
  final ranges = highlightRanges(text, words);
  if (ranges.isEmpty) return TextSpan(text: text);
  const bold = TextStyle(fontWeight: FontWeight.bold);
  final spans = <TextSpan>[];
  var pos = 0;
  for (final (start, end) in ranges) {
    if (start > pos) spans.add(TextSpan(text: text.substring(pos, start)));
    spans.add(TextSpan(text: text.substring(start, end), style: bold));
    pos = end;
  }
  if (pos < text.length) spans.add(TextSpan(text: text.substring(pos)));
  return TextSpan(children: spans);
}

/// Full-text search over the whole documentation. Pops with the URL to open.
class SearchPage extends StatefulWidget {
  const SearchPage({super.key});

  @override
  State<SearchPage> createState() => _SearchPageState();
}

class _SearchPageState extends State<SearchPage> {
  final _settings = SettingsStore();
  final _field = TextEditingController();
  List<DocEntry>? _entries;
  bool _offlineError = false;
  bool _failed = false;
  List<String> _recent = [];
  String _query = '';

  @override
  void initState() {
    super.initState();
    _loadIndex();
    _refreshRecent();
  }

  @override
  void dispose() {
    _field.dispose();
    super.dispose();
  }

  Future<void> _refreshRecent() async {
    final recent = await _settings.recentSearches();
    if (mounted) setState(() => _recent = recent);
  }

  void _loadIndex() {
    setState(() {
      _failed = false;
      _offlineError = false;
    });
    SearchIndex.instance.load().then(
      (e) {
        if (mounted) setState(() => _entries = e);
      },
      onError: (Object error) {
        if (!mounted) return;
        setState(() {
          _failed = true;
          _offlineError = error is SocketException;
        });
      },
    );
  }

  void _setQuery(String v) => setState(() => _query = v);

  Future<void> _open(String url) async {
    await _settings.addRecentSearch(_query);
    if (mounted) Navigator.pop(context, url);
  }

  @override
  Widget build(BuildContext context) {
    final words = SearchIndex.tokens(_query);
    final results = _entries == null
        ? const <SearchResult>[]
        : SearchIndex.search(_entries!, _query, english: S.isEn);
    return Scaffold(
      appBar: AppBar(
        title: TextField(
          controller: _field,
          autofocus: true,
          decoration: InputDecoration(
            hintText: S.t('ძიება დოკუმენტაციაში', 'Search the documentation'),
            border: InputBorder.none,
          ),
          textInputAction: TextInputAction.search,
          onChanged: _setQuery,
          onSubmitted: (v) async {
            await _settings.addRecentSearch(v);
            await _refreshRecent();
          },
        ),
      ),
      body: Builder(
        builder: (context) {
          if (_failed) return _message(retry: true);
          if (_entries == null) {
            return const Center(child: CircularProgressIndicator());
          }
          if (_query.trim().length < 2) return _recentList(context);
          if (results.isEmpty) return _message(empty: true);
          return ListView.separated(
            itemCount: results.length,
            separatorBuilder: (_, _) => const Divider(height: 1),
            itemBuilder: (context, i) {
              final r = results[i];
              final isSection =
                  r.entry.pageTitle.isNotEmpty &&
                  r.entry.pageTitle != r.entry.title;
              return ListTile(
                title: Text.rich(highlightSpan(r.entry.title, words)),
                subtitle: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    if (isSection)
                      Text(
                        r.entry.pageTitle,
                        style: TextStyle(
                          color: Theme.of(context).colorScheme.primary,
                        ),
                      ),
                    if (r.snippet.isNotEmpty)
                      Text.rich(
                        highlightSpan(r.snippet, words),
                        maxLines: 3,
                        overflow: TextOverflow.ellipsis,
                      ),
                  ],
                ),
                onTap: () => _open(r.entry.url),
              );
            },
          );
        },
      ),
    );
  }

  Widget _message({bool retry = false, bool empty = false}) {
    final String text;
    if (empty) {
      final q = _query.trim();
      text = S.t(
        'ვერაფერი მოიძებნა: „$q“.\nსცადეთ სხვა ან უფრო მოკლე სიტყვა.',
        'Nothing found for “$q”.\nTry a different or shorter word.',
      );
    } else if (_offlineError) {
      text = S.t(
        'ძიების ბაზა ჯერ არ არის ჩამოტვირთული. ერთხელ მაინც საჭიროა ინტერნეტი, შემდეგ ძიება ოფლაინაც იმუშავებს.',
        'The search index is not downloaded yet. It needs internet once; after that search also works offline.',
      );
    } else {
      text = S.t(
        'ძიების ბაზის ჩატვირთვა ვერ მოხერხდა. სცადეთ ცოტა ხანში.',
        'The search index could not be loaded. Please try again in a moment.',
      );
    }
    return Center(
      child: Padding(
        padding: const EdgeInsets.all(24),
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Text(text, textAlign: TextAlign.center),
            if (retry) ...[
              const SizedBox(height: 16),
              FilledButton(
                onPressed: _loadIndex,
                child: Text(S.t('ხელახლა ცდა', 'Try again')),
              ),
            ],
          ],
        ),
      ),
    );
  }

  Widget _recentList(BuildContext context) {
    if (_recent.isEmpty) {
      return Center(
        child: Text(
          S.t('ჩაწერეთ მინიმუმ 2 სიმბოლო', 'Type at least 2 characters'),
        ),
      );
    }
    return ListView(
      children: [
        ListTile(
          title: Text(
            S.t('ბოლო ძიებები', 'Recent searches'),
            style: Theme.of(context).textTheme.titleSmall,
          ),
          trailing: TextButton(
            onPressed: () async {
              await _settings.clearRecentSearches();
              if (mounted) setState(() => _recent = []);
            },
            child: Text(S.t('გასუფთავება', 'Clear')),
          ),
        ),
        for (final q in _recent)
          ListTile(
            leading: const Icon(Icons.history),
            title: Text(q),
            onTap: () {
              _field.text = q;
              _field.selection = TextSelection.collapsed(offset: q.length);
              _setQuery(q);
            },
            trailing: IconButton(
              icon: const Icon(Icons.close),
              tooltip: S.t('წაშლა', 'Remove'),
              onPressed: () async {
                await _settings.removeRecentSearch(q);
                await _refreshRecent();
              },
            ),
          ),
      ],
    );
  }
}
