# SmartTube Revamp for MacOS

A native **SwiftUI YouTube client for macOS**, featuring two built-in playback engines, a desktop-friendly interface, channel discovery, and extensive customization.

A Mac-focused fork of [SmartTubeIOS](https://github.com/milika/SmartTubeIOS), inspired by [SmartTube for Android](https://github.com/yuliskov/SmartTube).

**[Download for Mac](https://github.com/kitrewkihbv-hub/SmartTube-Revamped-For-MacOS/releases)** · **[Report a bug](https://github.com/kitrewkihbv-hub/SmartTube-Revamped-For-MacOS/issues)** · **[Builds](https://github.com/kitrewkihbv-hub/SmartTube-Revamped-For-MacOS/actions)**

> Requires **macOS 14 Sonoma or later**. Published macOS builds support Apple silicon and Intel. This is an independent project—not an official YouTube or Google app.

## Screenshots

A preview with a custom title, purple accent, and Pure OLED Black theme. Account names are hidden for privacy.

### Home

<p align="center">
  <img src="https://raw.githubusercontent.com/kitrewkihbv-hub/SmartTube-Revamped-For-MacOS/2e2be99546a10562e2061da5da998a20afccf94b/docs/screenshots/macos-home.png" width="1000" alt="SmartTube Home feed with videos, Shorts, and the desktop sidebar">
</p>

### Player

<p align="center">
  <img src="https://raw.githubusercontent.com/kitrewkihbv-hub/SmartTube-Revamped-For-MacOS/2e2be99546a10562e2061da5da998a20afccf94b/docs/screenshots/macos-player.png" width="1000" alt="SmartTube watch page with playback controls and Up Next">
</p>

### Appearance & Colors

<p align="center">
  <img src="https://raw.githubusercontent.com/kitrewkihbv-hub/SmartTube-Revamped-For-MacOS/2e2be99546a10562e2061da5da998a20afccf94b/docs/screenshots/macos-appearance.png" width="1000" alt="SmartTube appearance settings, themes, custom title, and app icons">
</p>

## Install on macOS

1. Download **`SmartTube-macOS.dmg`** from [Releases](https://github.com/kitrewkihbv-hub/SmartTube-Revamped-For-MacOS/releases).
2. Open the disk image.
3. Drag **SmartTube** into **Applications**.
4. Launch SmartTube from Applications.

**Updating?** Quit SmartTube completely before replacing the existing app.

Prefer a ZIP? Download **`SmartTube-macOS.app.zip`**, extract it, and move `SmartTube.app` into Applications.

### First launch

Direct-download builds are **ad-hoc signed**, not Developer ID notarized. macOS may display a warning.

Only proceed if you trust the source. Use **System Settings → Privacy & Security → Open Anyway** when available.

### Verify a download

Releases include `SHA256SUMS.txt`. Calculate your downloaded file’s checksum:

```bash
shasum -a 256 ~/Downloads/SmartTube-macOS.dmg
```

Compare it with the published checksum. A matching checksum checks file integrity; it does not replace publisher verification or notarization.

## Features

Availability depends on the installed build, selected player, account, and video. Branch builds may include improvements not yet merged into the default source branch.

### Two built-in players

| Player | Description |
|---|---|
| **Google Player — Direct** | Native AVPlayer-based playback with custom controls, quality selection, subtitles, and transcript search on supported videos. |
| **IFrame Player — YouTube Embed** | YouTube’s embedded web player, hosted inside the app. Playback depends on YouTube’s embedding and sign-in restrictions. |

Switch players using the player-engine menu. Changing engines cannot guarantee playback of a video blocked by YouTube.

### Playback

- Playback speed and quality controls, depending on the player and video
- Previous and next video controls
- Cinema and fullscreen options
- macOS Now Playing integration
- Optional prevention of display sleep during playback
- External-player options
- Local playback of downloaded videos

### Mini-player & Picture-in-Picture

- **In-app mini-player:** keep watching while browsing Home or channels.
- **SmartTube PiP:** open a separate, resizable floating window with either built-in player.
- **macOS native PiP:** available with supported Google Player playback.

SmartTube PiP has been user-tested with both players and over fullscreen apps.

> Native macOS PiP does not currently work reliably with IFrame YouTube. Use **SmartTube PiP** with that player instead.

### Search & channels

- Separate **Videos** and **Channels** search tabs
- Channel navigation from feed-card avatars and names
- Search suggestions, filters, and history
- Home, subscriptions, Shorts, playlists, history, and library views

Channel navigation depends on the metadata returned by YouTube. Missing metadata or network failures can prevent a channel from opening.

### Appearance & customization

- System, dark, and light appearance
- Dark surface presets, including **Pure OLED Black**
- Accent colors
- Custom top title
- App icon presets and custom images
- Custom wallpaper, dimming, and blur
- Feed layout and visibility controls
- Player preferences and subtitle styling

### Subtitles & transcripts

Supported direct-player playback paths include:

- Caption-track selection
- Subtitle font-size, text-color, and background customization
- Rolling captions with per-word timing where available
- Searchable transcripts

Caption availability and timing vary by video. Automatically generated captions may contain errors.

### More features

Availability varies by platform, player, account, and video:

- **SponsorBlock:** community-based segment skipping
- **DeArrow:** community titles and thumbnails
- Google sign-in using YouTube’s TV device-code flow
- Local subscriptions without a Google account
- RSS feeds
- Watch state and queue support
- Video downloads
- Comments and Like / Dislike support
- Audio-track selection on supported playback paths

Direct playback avoids YouTube’s embedded advertising interface. The IFrame player uses YouTube’s own interface and may show ads.

SponsorBlock depends on community submissions and does not remove every sponsored segment.

## Account storage & privacy

Recent macOS builds use **macOS Keychain** for session tokens and saved accounts.

Older Base64 JSON account files are migrated to Keychain. The legacy file is removed only after its entries have readable Keychain copies. Failed migration preserves the original file for a later retry.

Keychain may prompt for access with ad-hoc-signed builds. If access is denied, saved accounts may appear unavailable until access is allowed.

Deleting a legacy file does not erase copies in backups or snapshots.

Keychain protects credential storage—not every use of a token. Browser cookies, network handling, logging, and trust in downloaded builds remain separate concerns.

**Never share account tokens, cookies, sign-in codes, or account-vault files in bug reports.**

## Troubleshooting

### “Sign in to confirm you’re not a bot”

This message comes from YouTube. Both playback engines may be affected.

Signing into the app does not guarantee that YouTube’s embedded player has a usable web session.

Try:

- Switching player engines
- Opening the video in a browser
- If none of these work you need to wait a bit cuz I don't think theres anything u can do about it sadly

### MacOS Native Pip Sadly doesn't work with YouTube Iframe.
Choose **SmartTubes native PiP** in settings, instead of **macOS native PiP**.
MacOS Native PiP is not reliable with YouTubes IFrame player.

### Fullscreen is black or the layout overlaps

Install the latest appropriate build and fully quit the previous app before replacing it.

If the problem continues, include:

- Selected player engine
- Window size
- Appearance and wallpaper settings
- Steps to reproduce the issue

### A channel does not open

Some feed responses omit channel links. Additional metadata lookups may fail or return incomplete information.

Include whether you clicked the channel avatar or name, and whether it happened on Home or in Search.

### Quality, audio tracks, or captions differ between videos

Available formats depend on YouTube, the video, authentication, and the selected player.

Not every video supports every quality level, audio track, or caption option.

### Google Player Quality Change

some times google player glitches out and shows lower quality videos even if you have higher qualities selected, its recommended that you use YouTubes Iframe player as 
primary and google player as a backup.

## Build from source

You need:

- A Mac
- Xcode with its command-line tools selected
- [XcodeGen](https://github.com/yonaskolb/XcodeGen)

Build capabilities depend on the source revision you check out. Branch builds may contain changes not yet merged into the default branch.

```bash
git clone https://github.com/kitrewkihbv-hub/SmartTube-Revamped-For-MacOS.git
cd SmartTube-Revamped-For-MacOS
brew install xcodegen
./scripts/build-macos-release.sh
```

### Build output

```text
releases/
  SmartTube-macOS.app.zip
  SmartTube-macOS.dmg
  SHA256SUMS.txt
```

### Apple silicon only

```bash
SMARTTUBE_ARCHS="arm64" ./scripts/build-macos-release.sh
```

### Reuse build products

```bash
SMARTTUBE_DERIVED_DATA="$HOME/SmartTubeDerivedData" ./scripts/build-macos-release.sh
```

### Shared Apple-platform workspace

```bash
open SmartTube.xcworkspace
```

Keep signing credentials and private configuration local. Do not commit tokens, cookies, `Secrets.xcconfig`, or account credentials.

> Successful compilation, selected unit tests, and startup checks do **not** establish that every playback or UI interaction works on every Mac.

## Bug reports & ideas

Suggestions and bug reports are welcome!

Please include:

- macOS version
- Mac model and chip
- Installed build commit, if known
- Selected player engine
- Steps to reproduce the issue
- Expected and actual behavior
- Screenshots with personal information hidden

Release assets may be updated under the same version, so the build commit is especially useful.

[Report a bug or suggest an idea](https://github.com/kitrewkihbv-hub/SmartTube-Revamped-For-MacOS/issues)

## Credits

- [SmartTubeIOS](https://github.com/milika/SmartTubeIOS) — upstream Apple-platform project
- [SmartTube](https://github.com/yuliskov/SmartTube) — original Android project and inspiration
- [SponsorBlock](https://sponsor.ajay.app/) — community segment skipping
- [DeArrow](https://dearrow.ajay.app/) — community titles and thumbnails

Support the upstream developer on [Ko-fi](https://ko-fi.com/milikadelic).

## License

Licensed under [GPL-3.0](LICENSE).
