import 'dart:ui';

/// Minimal Georgian / English UI switch. `S.t(ka, en)` picks the text for the
/// language chosen in the app (default: Georgian on Georgian phones, English
/// everywhere else).
class S {
  static String lang = 'ka';

  static bool get isEn => lang == 'en';

  static String t(String ka, String en) => isEn ? en : ka;

  static String systemLang() =>
      PlatformDispatcher.instance.locale.languageCode == 'ka' ? 'ka' : 'en';
}
