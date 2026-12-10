# KuRemote — design

## Intent
A personal remote-desktop tool to replace AnyDesk, whose price the owner finds unreasonable.
It is for the owner's own use, under the owner's own name, and it is shared publicly for others.
The owner wants it complete and ready to use, with no running cost and nothing to maintain.

## Goals
- Control a Windows PC from an Android phone or another Windows PC, over the internet.
- App named KuRemote, with its own icon (dark blue, black and white), that works out of the box.
- No server to pay for or look after: by default it uses RustDesk's free public server.
- An own server stays possible later without code changes (two repository variables).
- Builds produced automatically, downloadable from the repository's releases.

## Non-goals
- macOS, Linux, iOS and web builds (the source supports them; the pipeline does not build them).
- An MSI installer, code signing of the Windows exe, Play Store listing.
- Account system or address-book server (RustDesk Server Pro features).

## Approaches considered
1. **Rebrand RustDesk (chosen by the owner).** Full AnyDesk-class features at once; the cost is a
   large codebase nobody reads end to end, long builds, and merging upstream updates by hand.
2. Write a small tool from scratch (WebRTC agent + browser viewer + signalling server).
   Every line understood, but far fewer features and the security burden on us.

## Design
- Source: upstream rustdesk/rustdesk imported unmodified in its own commit; the hbb_common
  submodule is vendored at the commit upstream pins, so the repository builds without submodules.
- Name: `APP_NAME` = "KuRemote" in `libs/hbb_common/src/config.rs`. Upstream treats any other name
  as a custom client: UI strings swap "RustDesk" for the app name, and the RustDesk update check
  is skipped. Visible names in the Windows resources, Android label and desktop title bar changed.
  Internal file names (rustdesk.exe, librustdesk) stay, to keep the build scripts unchanged.
- Android application id `com.kuremote.app`, so it can sit beside an installed RustDesk.
- Server: `RENDEZVOUS_SERVERS` and `RS_PUB_KEY` come from `KUREMOTE_SERVER` / `KUREMOTE_KEY` at
  compile time (`option_env!`), set from GitHub repository variables; unset or empty, they fall
  back to RustDesk's public server and key, as upstream ships. The API-server fallback no longer
  points at admin.rustdesk.com: with the public server there is no API server at all.
- Server: unmodified rustdesk-server (hbbs + hbbr) in Docker, `-k _` so only clients with the key
  connect; `server/install.sh` sets it up on Ubuntu and prints the two values.
- Pipeline: `.github/workflows/kuremote-build.yml`, derived from upstream's flutter-build.yml,
  builds Windows x64 (single-file portable exe) and Android arm64 (apk) and replaces the
  `nightly` release on every build.
- Icons: drawn by `res/kuremote/make_icons.py` (white monitor with a K on a dark-blue-to-black tile).

## Known limits
- RustDesk's public server is a free service outside the owner's control: relayed sessions can be
  slow at busy times, and RustDesk may change its terms.

## Left open
- Android signing key: debug-signed until the owner adds signing secrets (updates need a reinstall).
- Pulling upstream RustDesk updates: manual, by re-importing and re-applying the KuRemote commits.
