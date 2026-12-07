import 'package:flutter_test/flutter_test.dart';
import 'package:gisosdoc/url_utils.dart';

void main() {
  group('canonicalUrl', () {
    test('drops fragment, index.html and adds a trailing slash', () {
      expect(
        canonicalUrl('https://osdoc.qgis.ge/QGIS/intro#section'),
        'https://osdoc.qgis.ge/QGIS/intro/',
      );
      expect(
        canonicalUrl('https://osdoc.qgis.ge/QGIS/intro/index.html'),
        'https://osdoc.qgis.ge/QGIS/intro/',
      );
      expect(canonicalUrl('https://osdoc.qgis.ge'), 'https://osdoc.qgis.ge/');
    });

    test('is the same for every spelling of one page', () {
      final a = canonicalUrl('HTTPS://OSDOC.QGIS.GE/en/about/#top');
      final b = canonicalUrl('http://osdoc.qgis.ge/en/about');
      expect(a, b);
      expect(a, 'https://osdoc.qgis.ge/en/about/');
    });

    test('keeps files, queries and percent-encoded Georgian paths', () {
      expect(
        canonicalUrl('https://osdoc.qgis.ge/files/book.pdf'),
        'https://osdoc.qgis.ge/files/book.pdf',
      );
      expect(
        canonicalUrl('https://osdoc.qgis.ge/search/?q=a'),
        'https://osdoc.qgis.ge/search/?q=a',
      );
      const encoded = 'https://osdoc.qgis.ge/%E1%83%A8%E1%83%94/';
      expect(canonicalUrl(encoded), encoded);
    });

    test('leaves non-http text alone', () {
      expect(canonicalUrl('not a url'), 'not a url');
    });
  });

  group('languages', () {
    test('urlLang', () {
      expect(urlLang('https://osdoc.qgis.ge/en/'), 'en');
      expect(urlLang('https://osdoc.qgis.ge/en'), 'en');
      expect(urlLang('https://osdoc.qgis.ge/about/'), 'ka');
      expect(urlLang('https://osdoc.qgis.ge/english/'), 'ka');
      expect(urlLang('https://example.com/en/'), isNull);
    });

    test('equivalentUrl maps between the two language trees', () {
      expect(
        equivalentUrl('https://osdoc.qgis.ge/Dev_ops/intro/', 'en'),
        'https://osdoc.qgis.ge/en/Dev_ops/intro/',
      );
      expect(
        equivalentUrl('https://osdoc.qgis.ge/en/Dev_ops/intro/#x', 'ka'),
        'https://osdoc.qgis.ge/Dev_ops/intro/#x',
      );
      expect(
        equivalentUrl('https://osdoc.qgis.ge/en/', 'ka'),
        'https://osdoc.qgis.ge/',
      );
      expect(
        equivalentUrl('https://osdoc.qgis.ge/', 'en'),
        'https://osdoc.qgis.ge/en/',
      );
      expect(
        equivalentUrl('https://osdoc.qgis.ge/en/a/', 'en'),
        'https://osdoc.qgis.ge/en/a/',
      );
      expect(equivalentUrl('https://example.com/a/', 'en'), isNull);
    });

    test('languageHome', () {
      expect(languageHome('ka'), 'https://osdoc.qgis.ge/');
      expect(languageHome('en'), 'https://osdoc.qgis.ge/en/');
    });
  });

  test('parseSitemap keeps only canonical site pages', () {
    const xml = '''
<urlset>
 <url><loc>https://osdoc.qgis.ge/</loc></url>
 <url><loc> https://osdoc.qgis.ge/en/about </loc></url>
 <url><loc>https://other.example/x/</loc></url>
</urlset>''';
    expect(parseSitemap(xml), {
      'https://osdoc.qgis.ge/',
      'https://osdoc.qgis.ge/en/about/',
    });
    expect(parseSitemap(''), isEmpty);
  });
}
