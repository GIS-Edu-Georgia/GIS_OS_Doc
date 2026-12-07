import 'package:flutter_test/flutter_test.dart';
import 'package:gisosdoc/search.dart';

const root = 'https://osdoc.qgis.ge/';

DocEntry page(String path, String title, [String text = '']) =>
    DocEntry('$root$path', title, title, text);

DocEntry section(
  String path,
  String anchor,
  String title,
  String pageTitle, [
  String text = '',
]) => DocEntry('$root$path#$anchor', title, pageTitle, text);

List<String> titles(List<DocEntry> entries, String q, {bool en = false}) => [
  for (final r in SearchIndex.search(entries, q, english: en)) r.entry.title,
];

void main() {
  test('title matches beat body-only matches', () {
    final entries = [
      page('a/', 'Overview', 'this page talks about rasters at length'),
      page('b/', 'Rasters', 'short'),
      page('c/', 'Working with rasters', 'other'),
    ];
    expect(titles(entries, 'rasters'), [
      'Rasters',
      'Working with rasters',
      'Overview',
    ]);
  });

  test('every word of the query must match', () {
    final entries = [
      page('a/', 'Install QGIS', 'steps for windows'),
      page('b/', 'Install GRASS', 'steps for linux'),
    ];
    expect(titles(entries, 'install qgis'), ['Install QGIS']);
    expect(titles(entries, 'windows qgis'), ['Install QGIS']);
  });

  test('results are limited to the chosen language', () {
    final entries = [page('a/', 'Layers', 'x'), page('en/a/', 'Layers', 'x')];
    expect(SearchIndex.search(entries, 'layers', english: false), hasLength(1));
    expect(
      SearchIndex.search(entries, 'layers', english: false).single.entry.url,
      '${root}a/',
    );
    expect(
      SearchIndex.search(entries, 'layers', english: true).single.entry.url,
      '${root}en/a/',
    );
  });

  test('duplicates are removed and one page cannot flood the list', () {
    final dup = section('a/', 's1', 'Setup', 'Guide', 'setup text');
    final entries = [
      page('a/', 'Guide', 'setup'),
      dup,
      dup,
      section('a/', 's2', 'Setup two', 'Guide', 'setup'),
      section('a/', 's3', 'Setup three', 'Guide', 'setup'),
      section('a/', 's4', 'Setup four', 'Guide', 'setup'),
    ];
    final results = SearchIndex.search(entries, 'setup', english: false);
    expect(
      results.where((r) => r.entry.url.startsWith('${root}a/')),
      hasLength(3),
    );
    expect(results.map((r) => r.entry.url).toSet(), hasLength(results.length));
  });

  test('a short query and no match give an empty list', () {
    final entries = [page('a/', 'Layers')];
    expect(titles(entries, 'l'), isEmpty);
    expect(titles(entries, 'zzzz'), isEmpty);
  });

  test('Georgian text is searchable', () {
    final entries = [page('a/', 'შესავალი', 'რასტრული მონაცემები')];
    expect(titles(entries, 'რასტრ'), ['შესავალი']);
  });

  test('snippets are centred on the match', () {
    final text = '${'x ' * 60}needle${' y' * 60}';
    final r = SearchIndex.search(
      [page('a/', 'Page', text)],
      'needle',
      english: false,
    ).single;
    expect(r.snippet, contains('needle'));
    expect(r.snippet.startsWith('…'), isTrue);
    expect(r.snippet.length, lessThan(150));
  });

  group('highlighting', () {
    test('finds and merges ranges, ignoring case', () {
      expect(highlightRanges('QGIS and qgis', ['qgis']), [(0, 4), (9, 13)]);
      expect(highlightRanges('abcd', ['ab', 'bc']), [(0, 3)]);
      expect(highlightRanges('abc', ['zz']), isEmpty);
    });

    test('spans keep the full text', () {
      final span = highlightSpan('Use QGIS today', ['qgis']);
      expect(span.toPlainText(), 'Use QGIS today');
      expect(span.children, hasLength(3));
    });
  });

  group('index parsing', () {
    test('parses docs and strips markup', () {
      const raw = '''
{"docs":[
 {"location":"","title":"Home","text":"<p>Hello &amp; welcome</p>"},
 {"location":"a/#s","title":"Section","text":"body"},
 {"location":"a/","title":"Page A","text":""}
]}''';
      final e = parseSearchIndex(raw);
      expect(e, hasLength(3));
      expect(e.first.text, 'Hello & welcome');
      expect(e[1].pageTitle, 'Page A');
      expect(e[1].isPage, isFalse);
      expect(e[2].isPage, isTrue);
    });

    test('rejects data that is not an index', () {
      expect(
        () => parseSearchIndex('<html>portal</html>'),
        throwsFormatException,
      );
      expect(() => parseSearchIndex('{"nodocs":1}'), throwsFormatException);
    });
  });
}
