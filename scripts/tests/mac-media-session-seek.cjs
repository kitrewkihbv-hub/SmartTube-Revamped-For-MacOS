// Exercise the exact macOS WKUserScript without a macOS/WebKit dependency.
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const swift = fs.readFileSync('SmartTubeIOS/Sources/SmartTubeIOS/Views/Player/TOSPlayerViewModel.swift', 'utf8');
const script = swift.split('static let macMediaSessionSeekJS = """')[1].split('"""')[0];
const handlers = {}, events = {}, positions = [];
function makeVideo() {
  return {tagName: 'VIDEO', duration: 200, currentTime: 40, playbackRate: 1.5,
    addEventListener() {}};
}
let video = makeVideo();
const session = {
  setActionHandler(action, handler) { handlers[action] = handler; },
  setPositionState(state) { positions.push(state); }
};
vm.runInNewContext(script, {
  navigator: {mediaSession: session},
  document: {querySelector: () => video, addEventListener: (name, handler) => { events[name] = handler; }}
});
handlers.seekto({action: 'seekto', seekTime: 125});
assert.equal(video.currentTime, 125);
assert.equal(positions.at(-1).position, 125);
assert.equal(positions.at(-1).playbackRate, 1.5);
// YouTube registering a later handler must not disconnect WebKit seeking.
session.setActionHandler('seekto', () => { throw Error('stale site handler'); });
handlers.seekto({action: 'seekto', seekTime: 999});
assert.equal(video.currentTime, 200);
handlers.seekto({action: 'seekto', seekTime: -4});
assert.equal(video.currentTime, 0);
handlers.seekforward({action: 'seekforward', seekOffset: 30});
assert.equal(video.currentTime, 30);
handlers.seekbackward({action: 'seekbackward', seekOffset: 10});
assert.equal(video.currentTime, 20);
handlers.seekto({action: 'seekto', seekTime: NaN});
assert.equal(video.currentTime, 20);
let played = false;
session.setActionHandler('play', () => { played = true; });
handlers.play();
assert.equal(played, true, 'non-seek actions remain owned by YouTube');
video = makeVideo();
events.loadedmetadata({target: video});
handlers.seekto({action: 'seekto', seekTime: 75});
assert.equal(video.currentTime, 75, 'replacement video is targeted');
video.duration = Infinity;
handlers.seekto({action: 'seekto', seekTime: 10});
assert.equal(video.currentTime, 75, 'unknown/live duration is not treated as seekable VOD');
vm.runInNewContext(script, {navigator: {}});
console.log('macOS embedded Media Session seek checks passed');
