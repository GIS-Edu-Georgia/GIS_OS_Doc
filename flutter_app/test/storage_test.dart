// ignore_for_file: depend_on_referenced_packages
import 'package:flutter_test/flutter_test.dart';
import 'package:gisosdoc/storage.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:shared_preferences_platform_interface/in_memory_shared_preferences_async.dart';
import 'package:shared_preferences_platform_interface/shared_preferences_async_platform_interface.dart';

SharedPreferencesAsync _prefs(Map<String, Object> data) {
  SharedPreferencesAsyncPlatform.instance =
      InMemorySharedPreferencesAsync.withData(data);
  return SharedPreferencesAsync();
}

void main() {
  group('bookmarks', () {
    test(
      'two pages with the same title are kept and deleted separately',
      () async {
        final store = BookmarkStore(prefs: _prefs({}));
        await store.add('Introduction', 'https://osdoc.qgis.ge/a/intro/');
        await store.add('Introduction', 'https://osdoc.qgis.ge/en/a/intro/');
        expect((await store.all()).map((b) => b.url), [
          'https://osdoc.qgis.ge/a/intro/',
          'https://osdoc.qgis.ge/en/a/intro/',
        ]);

        await store.remove('https://osdoc.qgis.ge/a/intro/#anchor');
        final left = await store.all();
        expect(left, hasLength(1));
        expect(left.single.url, 'https://osdoc.qgis.ge/en/a/intro/');
      },
    );

    test(
      'bookmarking a page twice keeps one entry with the newest title',
      () async {
        final store = BookmarkStore(prefs: _prefs({}));
        await store.add('Old', 'https://osdoc.qgis.ge/x/');
        await store.add('New', 'https://osdoc.qgis.ge/x#part');
        final all = await store.all();
        expect(all, hasLength(1));
        expect(all.single.title, 'New');
      },
    );

    test('old title -> url bookmarks are migrated and survive', () async {
      final prefs = _prefs({
        'QGIS intro': 'https://osdoc.qgis.ge/QGIS/intro/',
        'Plugins': 'https://osdoc.qgis.ge/QGIS/plugins/#list',
      });
      final store = BookmarkStore(prefs: prefs);
      final first = await store.all();
      expect(
        {for (final b in first) b.title: b.url},
        {
          'QGIS intro': 'https://osdoc.qgis.ge/QGIS/intro/',
          'Plugins': 'https://osdoc.qgis.ge/QGIS/plugins/',
        },
      );
      // Migrated for good: the old keys are gone, nothing is duplicated.
      final raw = await prefs.getAll();
      expect(raw.keys.toSet(), {
        'https://osdoc.qgis.ge/QGIS/intro/',
        'https://osdoc.qgis.ge/QGIS/plugins/',
      });
      expect((await store.all()), hasLength(2));
    });

    test('migration never drops a page when old and new data mix', () {
      final plan = planBookmarkMigration({
        'https://osdoc.qgis.ge/a/': 'Current title',
        'Old title': 'https://osdoc.qgis.ge/a/',
        'Other': 'https://osdoc.qgis.ge/b/',
        'broken': 'not a url',
      });
      expect(plan.entries, {
        'https://osdoc.qgis.ge/a/': 'Current title',
        'https://osdoc.qgis.ge/b/': 'Other',
      });
      expect(plan.toRemove, containsAll(['Old title', 'Other']));
      expect(plan.toRemove, isNot(contains('https://osdoc.qgis.ge/a/')));
      expect(plan.toWrite, {'https://osdoc.qgis.ge/b/': 'Other'});
    });

    test('empty and corrupted data gives an empty list', () async {
      expect(await BookmarkStore(prefs: _prefs({})).all(), isEmpty);
      expect(
        await BookmarkStore(prefs: _prefs({'x': 'no url', 'y': 'also no'}))
            .all(),
        isEmpty,
      );
    });
  });

  group('settings', () {
    test('invalid saved values fall back to safe defaults', () async {
      final s = SettingsStore(
        prefs: _prefs({'font_zoom': 999, 'ui_lang': 'fr'}),
      );
      expect(await s.fontZoom(), 100);
      expect(await s.uiLang(), isNull);
    });

    test('valid values are returned', () async {
      final s = SettingsStore(
        prefs: _prefs({'font_zoom': 115, 'ui_lang': 'en'}),
      );
      expect(await s.fontZoom(), 115);
      expect(await s.uiLang(), 'en');
    });

    test('recent searches: newest first, no duplicates, capped', () async {
      final s = SettingsStore(prefs: _prefs({}));
      await s.addRecentSearch('qgis');
      await s.addRecentSearch('raster');
      await s.addRecentSearch('QGIS');
      await s.addRecentSearch('a'); // too short, ignored
      expect(await s.recentSearches(), ['QGIS', 'raster']);
      for (var i = 0; i < 20; i++) {
        await s.addRecentSearch('word $i');
      }
      expect(
        (await s.recentSearches()),
        hasLength(SettingsStore.maxRecentSearches),
      );
      await s.removeRecentSearch('word 19');
      expect((await s.recentSearches()).first, 'word 18');
      await s.clearRecentSearches();
      expect(await s.recentSearches(), isEmpty);
    });

    test('corrupted recent searches do not crash', () async {
      final s = SettingsStore(prefs: _prefs({'recent_searches': '{oops'}));
      expect(await s.recentSearches(), isEmpty);
    });
  });

  group('history', () {
    test('same page with different anchors is one entry', () async {
      final h = HistoryStore(prefs: _prefs({}));
      await h.add('Page', 'https://osdoc.qgis.ge/p/');
      await h.add('Page', 'https://osdoc.qgis.ge/p/#a');
      await h.add('Other', 'https://osdoc.qgis.ge/o/');
      final all = await h.all();
      expect(all.map((b) => b.title), ['Other', 'Page']);
      await h.remove('https://osdoc.qgis.ge/p/');
      expect((await h.all()).map((b) => b.title), ['Other']);
    });

    test('corrupted history gives an empty list', () async {
      final h = HistoryStore(prefs: _prefs({'history': 'not json'}));
      expect(await h.all(), isEmpty);
    });
  });
}
