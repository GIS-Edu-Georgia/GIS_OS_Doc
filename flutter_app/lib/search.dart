import 'dart:convert';
import 'dart:io';

import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'package:path_provider/path_provider.dart';

import 'l10n.dart';

const _indexUrl = 'https://osdoc.qgis.ge/search/search_index.json';
const _siteRoot = 'https://osdoc.qgis.ge/';

/// One searchable section of the documentation (a page or a heading in it).
class DocEntry {
  const DocEntry(this.url, this.title, this.pageTitle, this.text);
  final String url;
  final String title;
  final String pageTitle;
  final String text;
}

final _tags = RegExp(r'<[^>]*>');
final _spaces = RegExp(r'\s+');

List<DocEntry> _parse(String raw) {
  final docs = (jsonDecode(raw) as Map<String, dynamic>)['docs'] as List;
  final pageTitles = <String, String>{};
  for (final d in docs) {
    final loc = d['location'] as String;
    if (!loc.contains('#')) pageTitles[loc] = d['title'] as String;
  }
  return [
    for (final d in docs)
      DocEntry(
        _siteRoot + (d['location'] as String),
        (d['title'] as String).trim(),
        pageTitles[(d['location'] as String).split('#').first] ?? '',
        (d['text'] as String)
            .replaceAll(_tags, ' ')
            .replaceAll('&nbsp;', ' ')
            .replaceAll('&amp;', '&')
            .replaceAll('&lt;', '<')
            .replaceAll('&gt;', '>')
            .replaceAll('&quot;', '"')
            .replaceAll(_spaces, ' ')
            .trim(),
      ),
  ];
}

/// Downloads the site's MkDocs search index once and keeps a copy on the
/// phone, so search also works offline. Refreshed at most once a day.
class SearchIndex {
  SearchIndex._();
  static final instance = SearchIndex._();

  List<DocEntry>? _entries;

  Future<File> _file() async => File(
    '${(await getApplicationSupportDirectory()).path}/search_index.json',
  );

  Future<List<DocEntry>> load() async {
    final file = await _file();
    final exists = await file.exists();
    final stale =
        !exists ||
        DateTime.now().difference(await file.lastModified()) >
            const Duration(days: 1);

    if (stale) {
      try {
        final res = await http
            .get(Uri.parse(_indexUrl))
            .timeout(const Duration(seconds: 30));
        if (res.statusCode == 200) {
          final body = utf8.decode(res.bodyBytes);
          await file.writeAsString(body);
          final parsed = await compute(_parse, body);
          _entries = parsed;
          return parsed;
        }
      } catch (_) {
        // Offline or failed: fall back to the saved copy below.
      }
    }
    if (_entries != null) return _entries!;
    if (!exists) throw const SocketException('no index');
    final parsed = await compute(_parse, await file.readAsString());
    _entries = parsed;
    return parsed;
  }

  static List<({DocEntry entry, String snippet})> search(
    List<DocEntry> entries,
    String query, {
    required bool english,
  }) {
    final q = query.trim().toLowerCase();
    if (q.length < 2) return const [];
    final scored = <(int, DocEntry, String)>[];
    for (final e in entries) {
      // The index holds both languages; English pages live under /en/.
      if (e.url.startsWith('${_siteRoot}en/') != english) continue;
      final title = e.title.toLowerCase();
      final text = e.text.toLowerCase();
      var score = 0;
      if (title == q) {
        score += 100;
      } else if (title.contains(q)) {
        score += 50;
      }
      final i = text.indexOf(q);
      if (i >= 0) score += 10;
      if (score == 0) continue;
      String snippet;
      if (i >= 0) {
        final start = (i - 40).clamp(0, e.text.length);
        final end = (i + q.length + 80).clamp(0, e.text.length);
        snippet =
            '${start > 0 ? '…' : ''}${e.text.substring(start, end)}'
            '${end < e.text.length ? '…' : ''}';
      } else {
        snippet = e.text.length > 120 ? '${e.text.substring(0, 120)}…' : e.text;
      }
      scored.add((score, e, snippet));
    }
    scored.sort((a, b) => b.$1.compareTo(a.$1));
    return [for (final s in scored.take(100)) (entry: s.$2, snippet: s.$3)];
  }
}

/// Full-text search over the whole documentation. Pops with the URL to open.
class SearchPage extends StatefulWidget {
  const SearchPage({super.key});

  @override
  State<SearchPage> createState() => _SearchPageState();
}

class _SearchPageState extends State<SearchPage> {
  List<DocEntry>? _entries;
  String? _error;
  String _query = '';

  @override
  void initState() {
    super.initState();
    SearchIndex.instance.load().then(
      (e) => mounted ? setState(() => _entries = e) : null,
      onError: (_) => mounted
          ? setState(
              () => _error = S.t(
                'ძიებისთვის ერთხელ მაინც საჭიროა ინტერნეტი. სცადეთ თავიდან.',
                'Search needs internet at least once. Please try again.',
              ),
            )
          : null,
    );
  }

  @override
  Widget build(BuildContext context) {
    final results = _entries == null
        ? const <({DocEntry entry, String snippet})>[]
        : SearchIndex.search(_entries!, _query, english: S.isEn);
    return Scaffold(
      appBar: AppBar(
        title: TextField(
          autofocus: true,
          decoration: InputDecoration(
            hintText: S.t('ძიება დოკუმენტაციაში', 'Search the documentation'),
            border: InputBorder.none,
          ),
          textInputAction: TextInputAction.search,
          onChanged: (v) => setState(() => _query = v),
        ),
      ),
      body: Builder(
        builder: (context) {
          if (_error != null) {
            return Center(
              child: Padding(
                padding: const EdgeInsets.all(24),
                child: Text(_error!, textAlign: TextAlign.center),
              ),
            );
          }
          if (_entries == null) {
            return const Center(child: CircularProgressIndicator());
          }
          if (_query.trim().length < 2) {
            return Center(
              child: Text(
                S.t('ჩაწერეთ მინიმუმ 2 სიმბოლო', 'Type at least 2 characters'),
              ),
            );
          }
          if (results.isEmpty) {
            return Center(
              child: Text(S.t('ვერაფერი მოიძებნა', 'Nothing found')),
            );
          }
          return ListView.separated(
            itemCount: results.length,
            separatorBuilder: (_, _) => const Divider(height: 1),
            itemBuilder: (context, i) {
              final r = results[i];
              final isSection =
                  r.entry.pageTitle.isNotEmpty &&
                  r.entry.pageTitle != r.entry.title;
              return ListTile(
                title: Text(r.entry.title),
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
                      Text(
                        r.snippet,
                        maxLines: 3,
                        overflow: TextOverflow.ellipsis,
                      ),
                  ],
                ),
                onTap: () => Navigator.pop(context, r.entry.url),
              );
            },
          );
        },
      ),
    );
  }
}
