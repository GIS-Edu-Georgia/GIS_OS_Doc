import 'dart:convert';

import 'package:shared_preferences/shared_preferences.dart';
import 'package:shared_preferences_android/shared_preferences_android.dart';

import 'url_utils.dart';

/// Uses the same native SharedPreferences files ("bookmarks", "settings") as
/// the old Kotlin app, so bookmarks and font size survive the update.
SharedPreferencesAsync _open(String fileName) => SharedPreferencesAsync(
  options: SharedPreferencesAsyncAndroidOptions(
    backend: SharedPreferencesAndroidBackendLibrary.SharedPreferences,
    originalSharedPreferencesOptions: AndroidSharedPreferencesStoreOptions(
      fileName: fileName,
    ),
  ),
);

class Bookmark {
  const Bookmark(this.title, this.url);
  final String title;
  final String url;
}

bool _looksLikeUrl(String s) =>
    s.startsWith('https://') || s.startsWith('http://');

/// What [BookmarkStore] has to change to bring the saved data to the current
/// format. Old versions saved `title -> url`, so two pages with the same title
/// overwrote each other. The current format is `canonical url -> title`.
class BookmarkMigration {
  const BookmarkMigration(this.entries, this.toWrite, this.toRemove);

  /// All bookmarks after the migration: canonical url -> title.
  final Map<String, String> entries;

  /// New keys that still have to be written.
  final Map<String, String> toWrite;

  /// Old keys that have to be deleted once the new ones are written.
  final List<String> toRemove;
}

BookmarkMigration planBookmarkMigration(Map<String, Object?> saved) {
  final entries = <String, String>{};
  final toWrite = <String, String>{};
  final toRemove = <String>[];
  final keys = saved.keys.toList()..sort();

  // Current-format entries first, so they win over old ones for the same page:
  // keys that are already canonical, then URL keys that need normalising.
  final urlKeys = keys.where(_looksLikeUrl).toList();
  for (final key in urlKeys.where((k) => canonicalUrl(k) == k)) {
    final value = saved[key];
    if (value is String) entries[key] = value;
  }
  for (final key in urlKeys.where((k) => canonicalUrl(k) != k)) {
    final value = saved[key];
    if (value is! String) continue;
    final url = canonicalUrl(key);
    toRemove.add(key);
    if (entries.containsKey(url)) continue;
    entries[url] = value;
    toWrite[url] = value;
  }
  // Old-format entries: the key is the title, the value is the url.
  for (final key in keys.where((k) => !_looksLikeUrl(k))) {
    final value = saved[key];
    if (value is! String || !_looksLikeUrl(value)) continue; // unusable
    final url = canonicalUrl(value);
    toRemove.add(key);
    if (entries.containsKey(url)) continue;
    entries[url] = key;
    toWrite[url] = key;
  }
  return BookmarkMigration(entries, toWrite, toRemove);
}

class BookmarkStore {
  BookmarkStore({SharedPreferencesAsync? prefs})
    : _prefs = prefs ?? _open('bookmarks');

  final SharedPreferencesAsync _prefs;

  Future<List<Bookmark>> all() async {
    final Map<String, Object?> saved;
    try {
      saved = await _prefs.getAll();
    } catch (_) {
      return [];
    }
    final plan = planBookmarkMigration(saved);
    if (plan.toWrite.isNotEmpty || plan.toRemove.isNotEmpty) {
      try {
        // Write the new keys before removing the old ones: if anything fails
        // half-way, nothing is lost.
        for (final e in plan.toWrite.entries) {
          await _prefs.setString(e.key, e.value);
        }
        for (final key in plan.toRemove) {
          await _prefs.remove(key);
        }
      } catch (_) {}
    }
    final list = [
      for (final e in plan.entries.entries) Bookmark(e.value, e.key),
    ]..sort((a, b) => a.title.toLowerCase().compareTo(b.title.toLowerCase()));
    return list;
  }

  /// Saves (or renames) the bookmark for [url]; the page is the identity.
  Future<void> add(String title, String url) {
    final id = canonicalUrl(url);
    return _prefs.setString(id, title.trim().isEmpty ? id : title.trim());
  }

  Future<void> remove(String url) => _prefs.remove(canonicalUrl(url));
}

class SettingsStore {
  SettingsStore({SharedPreferencesAsync? prefs})
    : _prefs = prefs ?? _open('settings');

  final SharedPreferencesAsync _prefs;

  static const fontSizes = [85, 100, 115, 130];
  static const maxRecentSearches = 8;

  Future<int> fontZoom() async {
    try {
      final v = await _prefs.getInt('font_zoom');
      return fontSizes.contains(v) ? v! : 100;
    } catch (_) {
      return 100;
    }
  }

  Future<void> setFontZoom(int zoom) => _prefs.setInt('font_zoom', zoom);

  /// 'ka' or 'en'; null until the user picks one (then the phone language wins).
  Future<String?> uiLang() async {
    try {
      final v = await _prefs.getString('ui_lang');
      return v == 'ka' || v == 'en' ? v : null;
    } catch (_) {
      return null;
    }
  }

  Future<void> setUiLang(String lang) => _prefs.setString('ui_lang', lang);

  Future<String?> lastUrl() async {
    try {
      return await _prefs.getString('last_url');
    } catch (_) {
      return null;
    }
  }

  Future<void> setLastUrl(String url) => _prefs.setString('last_url', url);

  /// Recent search words, newest first.
  Future<List<String>> recentSearches() async {
    try {
      final raw = await _prefs.getString('recent_searches');
      if (raw == null) return [];
      return [
        for (final e in jsonDecode(raw) as List)
          if (e is String && e.trim().isNotEmpty) e,
      ];
    } catch (_) {
      return [];
    }
  }

  Future<void> addRecentSearch(String query) async {
    final q = query.trim();
    if (q.length < 2) return;
    final list = (await recentSearches())
        .where((e) => e.toLowerCase() != q.toLowerCase())
        .toList();
    list.insert(0, q);
    await _prefs.setString(
      'recent_searches',
      jsonEncode(list.take(maxRecentSearches).toList()),
    );
  }

  Future<void> removeRecentSearch(String query) async {
    final list = (await recentSearches()).where((e) => e != query).toList();
    await _prefs.setString('recent_searches', jsonEncode(list));
  }

  Future<void> clearRecentSearches() => _prefs.remove('recent_searches');
}

/// Recently opened pages, newest first (max 50), kept on the phone only.
class HistoryStore {
  HistoryStore({SharedPreferencesAsync? prefs})
    : _prefs = prefs ?? _open('settings');

  final SharedPreferencesAsync _prefs;
  static const _max = 50;

  Future<List<Bookmark>> all() async {
    try {
      final raw = await _prefs.getString('history');
      if (raw == null) return [];
      return [
        for (final e in jsonDecode(raw) as List)
          Bookmark(e['t'] as String, e['u'] as String),
      ];
    } catch (_) {
      return [];
    }
  }

  Future<void> add(String title, String url) async {
    final id = canonicalUrl(url);
    final list = (await all()).where((b) => canonicalUrl(b.url) != id).toList();
    list.insert(0, Bookmark(title, url));
    await _save(list.take(_max).toList());
  }

  Future<void> remove(String url) async {
    final id = canonicalUrl(url);
    await _save((await all()).where((b) => canonicalUrl(b.url) != id).toList());
  }

  Future<void> _save(List<Bookmark> list) => _prefs.setString(
    'history',
    jsonEncode([
      for (final b in list) {'t': b.title, 'u': b.url},
    ]),
  );
}
