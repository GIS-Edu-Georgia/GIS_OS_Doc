import 'dart:convert';

import 'package:flutter_test/flutter_test.dart';
import 'package:gisosdoc/offline_download.dart';

String msg(Map<String, Object?> m) => jsonEncode({'id': 1, ...m});

DlState run(List<Map<String, Object?>> messages) =>
    messages.fold(DlState.preparing, (state, m) => state.apply(msg(m)));

void main() {
  test('a full, clean download is completed', () {
    final s = run([
      {'t': 'total', 'n': 3},
      {'t': 'progress', 'done': 1, 'total': 3, 'fp': 0, 'fr': 0, 'bytes': 1000},
      {'t': 'end', 'done': 3, 'total': 3, 'fp': 0, 'fr': 0, 'bytes': 3000},
    ]);
    expect(s.phase, DlPhase.completed);
    expect(s.savedPages, 3);
  });

  test('failed pages or files make it partial, never completed', () {
    expect(
      run([
        {'t': 'end', 'done': 3, 'total': 3, 'fp': 1, 'fr': 0, 'bytes': 1},
      ]).phase,
      DlPhase.partial,
    );
    expect(
      run([
        {'t': 'end', 'done': 3, 'total': 3, 'fp': 0, 'fr': 2, 'bytes': 1},
      ]).phase,
      DlPhase.partial,
    );
  });

  test('every page failing is a failure', () {
    final s = run([
      {'t': 'end', 'done': 3, 'total': 3, 'fp': 3, 'fr': 0, 'bytes': 0},
    ]);
    expect(s.phase, DlPhase.failed);
  });

  test('an empty sitemap fails instead of loading forever', () {
    final s = run([
      {'t': 'total', 'n': 0},
    ]);
    expect(s.phase, DlPhase.failed);
    expect(s.error, DlError.empty);
    expect(s.active, isFalse);
  });

  test('an unreachable sitemap fails with its own reason', () {
    final s = run([
      {'t': 'error', 'msg': 'sitemap'},
    ]);
    expect(s.phase, DlPhase.failed);
    expect(s.error, DlError.sitemap);
  });

  test('stopping early is not a success', () {
    final s = run([
      {'t': 'total', 'n': 10},
      {
        't': 'end',
        'done': 4,
        'total': 10,
        'fp': 0,
        'fr': 0,
        'bytes': 1,
        'cancelled': true,
      },
    ]);
    expect(s.phase, DlPhase.cancelled);
  });

  test('ending before all pages were handled is partial', () {
    final s = run([
      {'t': 'end', 'done': 4, 'total': 10, 'fp': 0, 'fr': 0, 'bytes': 1},
    ]);
    expect(s.phase, DlPhase.partial);
  });

  test('a download that goes silent is not stuck forever', () {
    final downloading = run([
      {'t': 'total', 'n': 10},
      {'t': 'progress', 'done': 4, 'total': 10, 'fp': 0, 'fr': 0, 'bytes': 1},
    ]);
    expect(downloading.active, isTrue);
    expect(downloading.stalled().phase, DlPhase.partial);
    expect(DlState.preparing.stalled().phase, DlPhase.failed);
    expect(DlState.preparing.stalled().error, DlError.stalled);
    // A finished download is not changed by a late timeout.
    final done = run([
      {'t': 'end', 'done': 1, 'total': 1, 'fp': 0, 'fr': 0, 'bytes': 1},
    ]);
    expect(done.stalled().phase, DlPhase.completed);
  });

  test('garbage messages are ignored', () {
    final s = DlState.preparing;
    expect(s.apply('not json').phase, DlPhase.preparing);
    expect(s.apply('[1,2]').phase, DlPhase.preparing);
    expect(s.apply('{"t":"mystery"}').phase, DlPhase.preparing);
  });

  test('the script carries the job id and language', () {
    final js = offlineScript(id: 7, english: true);
    expect(js, startsWith('window.__dlId = 7; window.__dlEn = true;'));
    expect(js, contains('/sitemap.xml'));
  });
}
