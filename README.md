# Pacstall Programs

This is the default repository of pacscripts which [pacstall](https://github.com/pacstall/pacstall) uses to install software. You can fork this repository and add make your own package repository as long as it follows the basic structure:

```monospace
package-repository/
├── packages/
│   ├── example-package1/
│   │   ├── example-package1.pacscript
│   │   └── .SRCINFO
│   └── example-package2/
│       ├── example-package2.pacscript
│       └── .SRCINFO
├── scripts/
│   ├── srcinfo.sh
│   ├── custom-script1.sh
│   └── custom-script2.sh
├── distrolist
├── packagelist
└── srclist
```

You can then use the `pacstall -A` command to add a repository to your `pacstallrepo` list.
Consult the manpage (run `man 8 pacstall` and `man 5 pacstall`) for more info.

## How to setup the environment for pacscript development

If you need help making a pacscript, visit [our wiki](https://github.com/pacstall/pacstall/wiki/Pacscript-101).

This repository maintains a certain standard of commits. To ensure that your commits are up to the standard, we use [pre-commit](https://pre-commit.com/) hooks.

Here are the development dependencies that you need to install as a developer:

| Dependency | Purpose | How to install |
|:-----------|:-------:|----------------|
| [pre-commit](https://pre-commit.com/) | runs a series of formatting checks on git commits | `sudo pip install pre-commit` |
| [shellcheck](https://www.shellcheck.net/) | checks for formatting and scripting issues | `pacstall -I shellcheck-bin` |
| [shfmt](https://pkg.go.dev/mvdan.cc/sh/v3) | attempts to correct certain formatting issues | `pacstall -I shfmt-bin` |
| [editor-config](https://editorconfig.org/#download) | ensures proper tabs when using a file editor | Install the plugin for your preferred editor |

After the dependencies are installed simply clone this repository, and use `pre-commit install` to install the pre-configured hooks to your cloned repository.

Now, whenever you try to commit a patch all the configured hooks will run and block/fix your code so that it adheres to or standards.

In case for some reason (false positives etc), you want to skip the hooks commit using `git commit --no-verify`

Additionally, we have created the following tools to improve package maintenance:

| Maintainence Tool | Purpose | How to install |
|:-----------------|:-------:|----------------|
| [pacup](https://github.com/pacstall/pacup) | keep packages up to date | `pacstall -I pacup` (stable) or `pacstall -I pacup-git` (develop) |
| [quality-assurance.sh](https://github.com/pacstall/pacstall/blob/master/misc/scripts/quality-assurance.sh) | test PRs before being merged | `pacstall -Qa` (built-in, pacstall) |
| [srcinfo.sh](https://github.com/pacstall/pacstall-programs/blob/master/scripts/srcinfo.sh) | generate and read repo data | `./scripts/srcinfo.sh` (built-in, pacstall-programs) |

## Outdated packages

This report is generated from package .SRCINFO metadata. GitHub source URLs are mapped to their repository's latest stable release and compared with the packaged pkgver. Only packages confirmed to be behind upstream are listed.

<!-- package-tracker:start -->

_Last checked: 2026-12-31 23:07 UTC_

**Coverage:** 389 checked · 252 outdated · 127 up to date · 10 ahead · 342 untracked · 206 ignored.

| Package | Packaged version | Latest upstream | Release |
|:--------|-----------------:|----------------:|:--------|
| [abdownloadmanager](packages/abdownloadmanager) | 1.10.1 | 1.12.0 | [release](https://github.com/amir1376/ab-download-manager/releases/tag/v1.12.0) |
| [age-plugin-yubikey](packages/age-plugin-yubikey) | 0.5.1 | 0.6.0 | [release](https://github.com/str4d/age-plugin-yubikey/releases/tag/v0.6.0) |
| [amf-headers](packages/amf-headers) | 1.5.2 | 1.5.3 | [release](https://github.com/GPUOpen-LibrariesAndSDKs/AMF/releases/tag/v1.5.3) |
| [an-anime-game-launcher-bin](packages/an-anime-game-launcher-bin) | 3.19.7 | 3.19.9 | [release](https://github.com/an-anime-team/an-anime-game-launcher/releases/tag/3.19.9) |
| [ani-cli-bin](packages/ani-cli-bin) | 5.0 | 5.2 | [release](https://github.com/pystardust/ani-cli/releases/tag/v5.2) |
| [anytype-deb](packages/anytype-deb) | 0.55.5 | 0.58.0 | [release](https://github.com/anyproto/anytype-ts/releases/tag/v0.58.0) |
| [appimagelauncher-deb](packages/appimagelauncher-deb) | 2.2.0 | 3.0.0-beta-3 | [release](https://github.com/TheAssassin/AppImageLauncher/releases/tag/v3.0.0-beta-3) |
| [apptainer-deb](packages/apptainer-deb) | 1.5.2 | 1.6.1 | [release](https://github.com/apptainer/apptainer/releases/tag/v1.6.1) |
| [apptainer-suid-deb](packages/apptainer-suid-deb) | 1.4.1 | 1.6.1 | [release](https://github.com/apptainer/apptainer/releases/tag/v1.6.1) |
| [arduino-cli-bin](packages/arduino-cli-bin) | 1.5.1 | 1.6.1 | [release](https://github.com/arduino/arduino-cli/releases/tag/v1.6.1) |
| [asdf-vm](packages/asdf-vm) | 0.20.0 | 0.20.3 | [release](https://github.com/asdf-vm/asdf/releases/tag/v0.20.3) |
| [aster-mail-deb](packages/aster-mail-deb) | 1.4.79 | 1.5.9 | [release](https://github.com/Aster-Privacy/Aster-Mail/releases/tag/v1.5.9) |
| [balena-etcher-deb](packages/balena-etcher-deb) | 2.1.6 | 2.1.12 | [release](https://github.com/balena-io/etcher/releases/tag/v2.1.12) |
| [bat-deb](packages/bat-deb) | 0.26.1 | 0.27.0 | [release](https://github.com/sharkdp/bat/releases/tag/v0.27.0) |
| [bookworm-breakout-deb](packages/bookworm-breakout-deb) | 1.7.0 | 1.7.1 | [release](https://github.com/mottipython/bookworm-breakout/releases/tag/v1.7.1) |
| [bottles](packages/bottles) | 52.0 | 67.13 | [release](https://github.com/bottlesdevs/Bottles/releases/tag/67.13) |
| [bottom-deb](packages/bottom-deb) | 0.14.1 | 0.16.1 | [release](https://github.com/ClementTsang/bottom/releases/tag/0.16.1) |
| [btop-bin](packages/btop-bin) | 1.4.7 | 1.4.8 | [release](https://github.com/aristocratos/btop/releases/tag/v1.4.8) |
| [chezmoi-deb](packages/chezmoi-deb) | 2.72.0 | 2.75.1 | [release](https://github.com/twpayne/chezmoi/releases/tag/v2.75.1) |
| [chwp-deb](packages/chwp-deb) | 1.239.71 | 1.239.93 | [release](https://github.com/RouHim/chwp/releases/tag/1.239.93) |
| [cromite-bin](packages/cromite-bin) | 148.0.7778.168 | 153.0.8010.37-11507ac1061b5ea227806f5e84db5a57df6ccf6a | [release](https://github.com/uazo/cromite/releases/tag/v153.0.8010.37-11507ac1061b5ea227806f5e84db5a57df6ccf6a) |
| [dbeaver-ce-deb](packages/dbeaver-ce-deb) | 25.3.1 | 26.3.1 | [release](https://github.com/dbeaver/dbeaver/releases/tag/26.3.1) |
| [digisensus-recorder-app](packages/digisensus-recorder-app) | 1.6.1 | 1.7.2 | [release](https://github.com/Digisensus/digisensus-recorder-linux/releases/tag/v1.7.2) |
| [direnv-bin](packages/direnv-bin) | 2.37.1 | 2.38.2 | [release](https://github.com/direnv/direnv/releases/tag/v2.38.2) |
| [distrobox](packages/distrobox) | 1.8.2.6 | 2.0.0 | [release](https://github.com/89luca89/distrobox/releases/tag/2.0.0) |
| [docker-buildx-plugin-bin](packages/docker-buildx-plugin-bin) | 0.35.0 | 0.39.1 | [release](https://github.com/docker/buildx/releases/tag/v0.39.1) |
| [docker-compose-plugin-bin](packages/docker-compose-plugin-bin) | 5.2.0 | 5.8.1 | [release](https://github.com/docker/compose/releases/tag/v5.8.1) |
| [dotdrop](packages/dotdrop) | 1.16.2 | 1.18.1 | [release](https://github.com/deadc0de6/dotdrop/releases/tag/v1.18.1) |
| [drawio-desktop-deb](packages/drawio-desktop-deb) | 30.0.4 | 33.0.9 | [release](https://github.com/jgraph/drawio-desktop/releases/tag/v33.0.9) |
| [dust-bin](packages/dust-bin) | 1.2.4 | 1.2.8 | [release](https://github.com/bootandy/dust/releases/tag/v1.2.8) |
| [electerm-deb](packages/electerm-deb) | 3.15.76 | 7.0.6 | [release](https://github.com/electerm/electerm/releases/tag/v7.0.6) |
| [electronmail-deb](packages/electronmail-deb) | 5.3.8 | 5.3.11 | [release](https://github.com/vladimiry/ElectronMail/releases/tag/v5.3.11) |
| [emby-server-deb](packages/emby-server-deb) | 4.9.5.0 | 4.10.3.0 | [release](https://github.com/MediaBrowser/Emby.Releases/releases/tag/4.10.3.0) |
| [erlang-language-platform](packages/erlang-language-platform) | 2026-08-10 | 2026-12-14 | [release](https://github.com/WhatsApp/erlang-language-platform/releases/tag/2026-12-14) |
| [erlfmt](packages/erlfmt) | 1.8.0 | 1.9.0 | [release](https://github.com/WhatsApp/erlfmt/releases/tag/v1.9.0) |
| [exercism-cli-bin](packages/exercism-cli-bin) | 3.5.8 | 3.5.9 | [release](https://github.com/exercism/cli/releases/tag/v3.5.9) |
| [facetimehd-firmware](packages/facetimehd-firmware) | 1.0.0 | 1.1.0 | [release](https://github.com/patjak/facetimehd-firmware/releases/tag/v1.1.0) |
| [fd-deb](packages/fd-deb) | 10.4.2 | 10.5.2 | [release](https://github.com/sharkdp/fd/releases/tag/v10.5.2) |
| [feishin-app](packages/feishin-app) | 1.13.0 | 1.17.0 | [release](https://github.com/jeffvli/feishin/releases/tag/v1.17.0) |
| [feroxbuster-bin](packages/feroxbuster-bin) | 2.13.1 | 2.14.0 | [release](https://github.com/epi052/feroxbuster/releases/tag/v2.14.0) |
| [ffnvcodec-headers](packages/ffnvcodec-headers) | 13.0.19.0 | 13.1.15.0 | [release](https://github.com/FFmpeg/nv-codec-headers/releases/tag/n13.1.15.0) |
| [floorp-bin](packages/floorp-bin) | 12.0.16 | 12.21.6 | [release](https://github.com/Floorp-Projects/Floorp/releases/tag/v12.21.6) |
| [flyctl-bin](packages/flyctl-bin) | 0.4.60 | 0.5.46 | [release](https://github.com/superfly/flyctl/releases/tag/v0.5.46) |
| [framework-system-bin](packages/framework-system-bin) | 0.6.5 | 0.6.7 | [release](https://github.com/FrameworkComputer/framework-system/releases/tag/v0.6.7) |
| [fzf-bin](packages/fzf-bin) | 0.74.2 | 0.77.0 | [release](https://github.com/junegunn/fzf/releases/tag/v0.77.0) |
| [galaxybudsclient-bin](packages/galaxybudsclient-bin) | 5.2.1 | 6.0.0 | [release](https://github.com/timschneeb/GalaxyBudsClient/releases/tag/6.0.0) |
| [ghostty-app](packages/ghostty-app) | 1.3.1 | 1.4.0 | [release](https://github.com/pkgforge-dev/ghostty-appimage/releases/tag/v1.4.0) |
| [git-credential-manager-core-deb](packages/git-credential-manager-core-deb) | 2.9.1 | 3.0.2 | [release](https://github.com/git-ecosystem/git-credential-manager/releases/tag/v3.0.2) |
| [git-delta-deb](packages/git-delta-deb) | 0.19.2 | 0.26.3 | [release](https://github.com/dandavison/delta/releases/tag/0.26.3) |
| [gitfiend-deb](packages/gitfiend-deb) | 0.45.3 | 1.0.4 | [release](https://github.com/GitFiend/Support/releases/tag/v1.0.4) |
| [github-cli-bin](packages/github-cli-bin) | 2.106.0 | 2.108.0 | [release](https://github.com/cli/cli/releases/tag/v2.108.0) |
| [github-cli-deb](packages/github-cli-deb) | 2.106.0 | 2.108.0 | [release](https://github.com/cli/cli/releases/tag/v2.108.0) |
| [gittype-bin](packages/gittype-bin) | 0.10.0 | 0.10.5 | [release](https://github.com/unhappychoice/gittype/releases/tag/v0.10.5) |
| [gleam-bin](packages/gleam-bin) | 1.19.2 | 1.20.0 | [release](https://github.com/gleam-lang/gleam/releases/tag/v1.20.0) |
| [glow-deb](packages/glow-deb) | 2.1.2 | 3.1.1 | [release](https://github.com/charmbracelet/glow/releases/tag/v3.1.1) |
| [gnucash](packages/gnucash) | 5.15 | 5.18 | [release](https://github.com/Gnucash/gnucash/releases/tag/5.18) |
| [go-task-deb](packages/go-task-deb) | 3.52.0 | 3.55.0 | [release](https://github.com/go-task/task/releases/tag/v3.55.0) |
| [godot-mono-bin](packages/godot-mono-bin) | 4.4 | 4.8-stable | [release](https://github.com/godotengine/godot/releases/tag/4.8-stable) |
| [gomuks-deb](packages/gomuks-deb) | 0.3.1 | 0.2612.0 | [release](https://github.com/gomuks/gomuks/releases/tag/v0.2612.0) |
| [goneovim-bin](packages/goneovim-bin) | 0.6.14 | 0.6.17 | [release](https://github.com/akiyosi/goneovim/releases/tag/v0.6.17) |
| [goose-cli-bin](packages/goose-cli-bin) | 1.47.0 | 1.64.0 | [release](https://github.com/aaif-goose/goose/releases/tag/v1.64.0) |
| [goverlay](packages/goverlay) | 1.7.4 | 2.1.1 | [release](https://github.com/benjamimgois/goverlay/releases/tag/2.1.1) |
| [goverlay-bin](packages/goverlay-bin) | 1.2.0 | 2.1.1 | [release](https://github.com/benjamimgois/goverlay/releases/tag/2.1.1) |
| [gtkhash](packages/gtkhash) | 1.5 | 2.1 | [release](https://github.com/gtkhash/gtkhash/releases/tag/v2.1) |
| [harmonoid-deb](packages/harmonoid-deb) | 0.3.32 | 0.3.40 | [release](https://github.com/alexmercerind2/harmonoid-releases/releases/tag/v0.3.40) |
| [helium-browser-bin](packages/helium-browser-bin) | 0.22.6.1 | 0.23.4.1 | [release](https://github.com/imputnet/helium-linux/releases/tag/0.23.4.1) |
| [herdr-bin](packages/herdr-bin) | 0.9.0 | 0.9.5 | [release](https://github.com/herdrdev/herdr/releases/tag/v0.9.5) |
| [heroic-games-launcher-deb](packages/heroic-games-launcher-deb) | 2.22.0 | 2.22.4 | [release](https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher/releases/tag/v2.22.4) |
| [hfdownloader-bin](packages/hfdownloader-bin) | 3.4.0 | 3.6.0 | [release](https://github.com/bodaay/HuggingFaceModelDownloader/releases/tag/v3.6.0) |
| [highlight-pointer-bin](packages/highlight-pointer-bin) | 1.2 | 1.3 | [release](https://github.com/swillner/highlight-pointer/releases/tag/v1.3) |
| [honkers-launcher-bin](packages/honkers-launcher-bin) | 1.14.0 | 1.14.1 | [release](https://github.com/an-anime-team/honkers-launcher/releases/tag/1.14.1) |
| [htop](packages/htop) | 3.5.2 | 3.5.3 | [release](https://github.com/htop-dev/htop/releases/tag/3.5.3) |
| [httptoolkit-deb](packages/httptoolkit-deb) | 1.5.1 | 1.28.0 | [release](https://github.com/httptoolkit/httptoolkit-desktop/releases/tag/v1.28.0) |
| [hydralauncher-deb](packages/hydralauncher-deb) | 4.0.3 | 5.0.4 | [release](https://github.com/hydralauncher/hydra/releases/tag/v5.0.4) |
| [hyperfine-bin](packages/hyperfine-bin) | 1.20.0 | 2.0.0 | [release](https://github.com/sharkdp/hyperfine/releases/tag/v2.0.0) |
| [hyprcursor-bin](packages/hyprcursor-bin) | 0.1.7 | 0.1.14 | [release](https://github.com/hyprwm/hyprcursor/releases/tag/v0.1.14) |
| [hyprland](packages/hyprland) | 0.35.0 | 0.57.2 | [release](https://github.com/hyprwm/Hyprland/releases/tag/v0.57.2) |
| [hyprland-bin](packages/hyprland-bin) | 0.45.2 | 0.57.2 | [release](https://github.com/hyprwm/Hyprland/releases/tag/v0.57.2) |
| [hyprlang](packages/hyprlang) | 0.5.0 | 0.6.8 | [release](https://github.com/hyprwm/hyprlang/releases/tag/v0.6.8) |
| [hyprpaper](packages/hyprpaper) | 0.4.0 | 0.8.5 | [release](https://github.com/hyprwm/hyprpaper/releases/tag/v0.8.5) |
| [hyprpicker](packages/hyprpicker) | 0.2.0 | 0.4.8 | [release](https://github.com/hyprwm/hyprpicker/releases/tag/v0.4.8) |
| [hyprwayland-scanner](packages/hyprwayland-scanner) | 0.3.4 | 0.4.6 | [release](https://github.com/hyprwm/hyprwayland-scanner/releases/tag/v0.4.6) |
| [i3status-rust](packages/i3status-rust) | 0.36.1 | 0.40.1 | [release](https://github.com/greshake/i3status-rust/releases/tag/v0.40.1) |
| [insomnia-deb](packages/insomnia-deb) | 13.0.2 | 13.5.0 | [release](https://github.com/Kong/insomnia/releases/tag/core%4013.5.0) |
| [internxt-deb](packages/internxt-deb) | 2.6.1 | 2.7.2 | [release](https://github.com/internxt/drive-desktop-linux/releases/tag/v2.7.2) |
| [iris-autocomplete-deb](packages/iris-autocomplete-deb) | 0.8.1 | 0.8.3 | [release](https://github.com/versenilvis/IRIS/releases/tag/v0.8.3) |
| [jellyfin-media-player-deb](packages/jellyfin-media-player-deb) | 1.11.1 | 1.12.0 | [release](https://github.com/jellyfin/jellyfin-desktop/releases/tag/v1.12.0) |
| [joplin-desktop-app](packages/joplin-desktop-app) | 3.7.1 | 3.7.27 | [release](https://github.com/laurent22/joplin/releases/tag/v3.7.27) |
| [jsonnet-bundler-bin](packages/jsonnet-bundler-bin) | 0.6.0 | 0.6.1 | [release](https://github.com/jsonnet-bundler/jsonnet-bundler/releases/tag/v0.6.1) |
| [jujutsu-bin](packages/jujutsu-bin) | 0.43.0 | 0.48.0 | [release](https://github.com/jj-vcs/jj/releases/tag/v0.48.0) |
| [kakoune-lsp](packages/kakoune-lsp) | 22.0.0 | 22.1.0 | [release](https://github.com/kakoune-lsp/kakoune-lsp/releases/tag/v22.1.0) |
| [kanata-bin](packages/kanata-bin) | 1.11.0 | 1.13.0 | [release](https://github.com/jtroo/kanata/releases/tag/v1.13.0) |
| [kde-rounded-corners](packages/kde-rounded-corners) | 0.10.0 | 0.11.0 | [release](https://github.com/matinlotfali/KDE-Rounded-Corners/releases/tag/v0.11.0) |
| [keepassxc](packages/keepassxc) | 2.7.12 | 2.8.0 | [release](https://github.com/keepassxreboot/keepassxc/releases/tag/2.8.0) |
| [koodo-reader-deb](packages/koodo-reader-deb) | 1.5.3 | 2.5.1 | [release](https://github.com/koodo-reader/koodo-reader/releases/tag/v2.5.1) |
| [kvantum](packages/kvantum) | 1.1.8 | 1.1.9 | [release](https://github.com/tsujan/Kvantum/releases/tag/V1.1.9) |
| [lact](packages/lact) | 0.10.1 | 0.10.2 | [release](https://github.com/ilya-zlobintsev/LACT/releases/tag/v0.10.2) |
| [lazygit](packages/lazygit) | 0.67.0 | 0.69.0 | [release](https://github.com/jesseduffield/lazygit/releases/tag/v0.69.0) |
| [legcord-deb](packages/legcord-deb) | 1.2.4 | 1.3.1 | [release](https://github.com/Legcord/Legcord/releases/tag/v1.3.1) |
| [lf-bin](packages/lf-bin) | 39 | 42 | [release](https://github.com/gokcehan/lf/releases/tag/r42) |
| [libaquamarine-bin](packages/libaquamarine-bin) | 0.5.0 | 0.16.0 | [release](https://github.com/hyprwm/aquamarine/releases/tag/v0.16.0) |
| [libation-deb](packages/libation-deb) | 14.3.1 | 14.6.1 | [release](https://github.com/LibationOrg/Libation/releases/tag/v14.6.1) |
| [libeditline-troglobit](packages/libeditline-troglobit) | 1.17.1 | 2.1.0 | [release](https://github.com/troglobit/editline/releases/tag/2.1.0) |
| [libgbinder-deb](packages/libgbinder-deb) | 1.1.42 | 1.6.1 | [release](https://github.com/jimed-rand/waydroid-archive/releases/tag/1.6.1) |
| [libglibutil-deb](packages/libglibutil-deb) | 1.0.79 | 1.6.1 | [release](https://github.com/jimed-rand/waydroid-archive/releases/tag/1.6.1) |
| [libhyprgraphics-bin](packages/libhyprgraphics-bin) | 0.1.1 | 0.9.0 | [release](https://github.com/hyprwm/hyprgraphics/releases/tag/v0.9.0) |
| [libhyprutils-bin](packages/libhyprutils-bin) | 0.2.3 | 0.14.5 | [release](https://github.com/hyprwm/hyprutils/releases/tag/v0.14.5) |
| [libtomlplusplus-header](packages/libtomlplusplus-header) | 3.4.0 | 3.5.3 | [release](https://github.com/marzer/tomlplusplus/releases/tag/v3.5.3) |
| [libxkbcommon](packages/libxkbcommon) | 1.13.2 | 1.13.3 | [release](https://github.com/xkbcommon/libxkbcommon/releases/tag/xkbcommon-1.13.3) |
| [livefaceswap-desktop-deb](packages/livefaceswap-desktop-deb) | 0.2.10 | 0.2.19 | [release](https://github.com/LiveFaceSwapAI/livefaceswap/releases/tag/v0.2.19) |
| [llama-swap-bin](packages/llama-swap-bin) | 283 | 287 | [release](https://github.com/mostlygeek/llama-swap/releases/tag/v287) |
| [mailspring-deb](packages/mailspring-deb) | 1.22.0 | 2.0.3 | [release](https://github.com/Foundry376/Mailspring/releases/tag/2.0.3) |
| [marktext-deb](packages/marktext-deb) | 0.19.1 | 0.24.0 | [release](https://github.com/marktext/marktext/releases/tag/v0.24.0) |
| [min-browser-deb](packages/min-browser-deb) | 1.35.5 | 1.35.8 | [release](https://github.com/minbrowser/min/releases/tag/v1.35.8) |
| [minipom-deb](packages/minipom-deb) | 0.11.3 | 0.11.4 | [release](https://github.com/tfkhdyt/minipom/releases/tag/v0.11.4) |
| [mold-bin](packages/mold-bin) | 2.42.0 | 3.1.0 | [release](https://github.com/rui314/mold/releases/tag/v3.1.0) |
| [morewaita-icon-theme](packages/morewaita-icon-theme) | 49 | 50.1 | [release](https://github.com/somepaulo/MoreWaita/releases/tag/v50.1) |
| [naps2-deb](packages/naps2-deb) | 8.3.2 | 8.6.1 | [release](https://github.com/cyanfish/naps2/releases/tag/v8.6.1) |
| [neovide-bin](packages/neovide-bin) | 0.15.2 | 0.17.7 | [release](https://github.com/neovide/neovide/releases/tag/0.17.7) |
| [neovim](packages/neovim) | 0.12.6 | 0.13.0 | [release](https://github.com/neovim/neovim/releases/tag/v0.13.0) |
| [neovim-app](packages/neovim-app) | 0.12.5 | 0.13.0 | [release](https://github.com/neovim/neovim/releases/tag/v0.13.0) |
| [neovim-deb](packages/neovim-deb) | 0.12.5 | 0.13.0 | [release](https://github.com/neovim/neovim-releases/releases/tag/v0.13.0) |
| [nerd-fonts](packages/nerd-fonts) | 3.4.0 | 3.5.1 | [release](https://github.com/ryanoasis/nerd-fonts/releases/tag/v3.5.1) |
| [nerd-fonts-cascadia-code](packages/nerd-fonts-cascadia-code) | 3.1.1 | 3.5.1 | [release](https://github.com/ryanoasis/nerd-fonts/releases/tag/v3.5.1) |
| [nerd-fonts-fira-code](packages/nerd-fonts-fira-code) | 3.4.0 | 3.5.1 | [release](https://github.com/ryanoasis/nerd-fonts/releases/tag/v3.5.1) |
| [nerd-fonts-hack](packages/nerd-fonts-hack) | 3.4.0 | 3.5.1 | [release](https://github.com/ryanoasis/nerd-fonts/releases/tag/v3.5.1) |
| [nidooffice-deb](packages/nidooffice-deb) | 0.13.4 | 0.13.8 | [release](https://github.com/stevedat/nidooffice-releases/releases/tag/v0.13.8) |
| [niri](packages/niri) | 26.04 | 26.12 | [release](https://github.com/niri-wm/niri/releases/tag/v26.12) |
| [notesnook-app](packages/notesnook-app) | 3.4.7 | 3.4.15 | [release](https://github.com/streetwriters/notesnook/releases/tag/v3.4.15) |
| [nuclei-bin](packages/nuclei-bin) | 3.9.0 | 3.11.1 | [release](https://github.com/projectdiscovery/nuclei/releases/tag/v3.11.1) |
| [nushell-bin](packages/nushell-bin) | 0.114.0 | 0.118.0 | [release](https://github.com/nushell/nushell/releases/tag/0.118.0) |
| [obs-backgroundremoval](packages/obs-backgroundremoval) | 1.3.7 | 2.1.0 | [release](https://github.com/royshil/obs-backgroundremoval/releases/tag/2.1.0) |
| [obs-backgroundremoval-deb](packages/obs-backgroundremoval-deb) | 1.3.7 | 2.1.0 | [release](https://github.com/royshil/obs-backgroundremoval/releases/tag/2.1.0) |
| [obs-studio](packages/obs-studio) | 32.1.2 | 33.1.0 | [release](https://github.com/obsproject/obs-studio/releases/tag/33.1.0) |
| [obs-studio-deb](packages/obs-studio-deb) | 32.1.2 | 33.1.0 | [release](https://github.com/obsproject/obs-studio/releases/tag/33.1.0) |
| [obsidian-deb](packages/obsidian-deb) | 1.14.4 | 1.16.2 | [release](https://github.com/obsidianmd/obsidian-releases/releases/tag/v1.16.2) |
| [ollama-bin](packages/ollama-bin) | 0.40.22 | 0.40.26 | [release](https://github.com/ollama/ollama/releases/tag/v0.40.26) |
| [onefetch-bin](packages/onefetch-bin) | 2.27.1 | 3.6.0 | [release](https://github.com/o2sh/onefetch/releases/tag/3.6.0) |
| [onlyoffice-desktopeditors-deb](packages/onlyoffice-desktopeditors-deb) | 9.4.0 | 10.0.0 | [release](https://github.com/ONLYOFFICE/DesktopEditors/releases/tag/v10.0.0) |
| [onnxruntime-bin](packages/onnxruntime-bin) | 1.27.0 | 1.32.0 | [release](https://github.com/microsoft/onnxruntime/releases/tag/v1.32.0) |
| [onnxruntime-gpu-bin](packages/onnxruntime-gpu-bin) | 1.22.0 | 1.32.0 | [release](https://github.com/microsoft/onnxruntime/releases/tag/v1.32.0) |
| [opencode-bin](packages/opencode-bin) | 1.19.3 | 2.7.0 | [release](https://github.com/anomalyco/opencode/releases/tag/v2.7.0) |
| [opencode-v2-bin](packages/opencode-v2-bin) | 2.6.7 | 2.7.0 | [release](https://github.com/anomalyco/opencode/releases/tag/v2.7.0) |
| [opentabletdriver-deb](packages/opentabletdriver-deb) | 0.6.5.1 | 0.6.8.1 | [release](https://github.com/OpenTabletDriver/OpenTabletDriver/releases/tag/v0.6.8.1) |
| [opentoonz](packages/opentoonz) | 1.7.1 | 1.8.0 | [release](https://github.com/opentoonz/opentoonz/releases/tag/v1.8.0) |
| [openvr](packages/openvr) | 2.15.6 | 2.18.4 | [release](https://github.com/ValveSoftware/openvr/releases/tag/v2.18.4) |
| [osu-lazer-app](packages/osu-lazer-app) | 2026.624.0 | 2026.1231.0-lazer | [release](https://github.com/ppy/osu/releases/tag/2026.1231.0-lazer) |
| [osu-lazer-tachyon-app](packages/osu-lazer-tachyon-app) | 2026.209.0 | 2026.1231.0-lazer | [release](https://github.com/ppy/osu/releases/tag/2026.1231.0-lazer) |
| [pap](packages/pap) | 0.15.0 | 0.16.0 | [release](https://github.com/talwat/pap/releases/tag/v0.16.0) |
| [papirus-icon-theme](packages/papirus-icon-theme) | 20250501 | 20260801 | [release](https://github.com/PapirusDevelopmentTeam/papirus-icon-theme/releases/tag/20260801) |
| [paseo-deb](packages/paseo-deb) | 0.22.4 | 0.23.2 | [release](https://github.com/getpaseo/paseo/releases/tag/v0.23.2) |
| [pcsx2-app](packages/pcsx2-app) | 2.6.3 | 2.8.2 | [release](https://github.com/PCSX2/pcsx2/releases/tag/v2.8.2) |
| [plasma-kara](packages/plasma-kara) | 0.7.3 | 1.1.0 | [release](https://github.com/dhruv8sh/kara/releases/tag/v1.1.0) |
| [pnpm-bin](packages/pnpm-bin) | 11.24.0 | 12.31.0 | [release](https://github.com/pnpm/pnpm/releases/tag/v12.31.0) |
| [pomatez-deb](packages/pomatez-deb) | 1.10.0 | 1.11.0 | [release](https://github.com/zidoro/pomatez/releases/tag/v1.11.0) |
| [popsicle](packages/popsicle) | 1.3.3 | 1.12.0 | [release](https://github.com/pop-os/popsicle/releases/tag/1.12.0) |
| [popsicle-app](packages/popsicle-app) | 1.3.3 | 1.12.0 | [release](https://github.com/pop-os/popsicle/releases/tag/1.12.0) |
| [portfolio-performance-bin](packages/portfolio-performance-bin) | 0.83.1 | 0.91.0 | [release](https://github.com/portfolio-performance/portfolio/releases/tag/0.91.0) |
| [ppsspp-app](packages/ppsspp-app) | 1.19.3 | 2.0.2 | [release](https://github.com/hrydgard/ppsspp/releases/tag/v2.0.2) |
| [protonmail-bridge-deb](packages/protonmail-bridge-deb) | 3.22.0 | 3.27.3 | [release](https://github.com/ProtonMail/proton-bridge/releases/tag/v3.27.3) |
| [protonplus](packages/protonplus) | 0.5.21 | 0.6.10 | [release](https://github.com/Vysp3r/ProtonPlus/releases/tag/v0.6.10) |
| [pulsar-deb](packages/pulsar-deb) | 1.131.1 | 1.133.1 | [release](https://github.com/pulsar-edit/pulsar/releases/tag/v1.133.1) |
| [python3-gbinder-deb](packages/python3-gbinder-deb) | 1.1.2 | 1.6.1 | [release](https://github.com/jimed-rand/waydroid-archive/releases/tag/1.6.1) |
| [python3-pypresence](packages/python3-pypresence) | 4.6.1 | 4.6.2 | [release](https://github.com/qwertyquerty/pypresence/releases/tag/v4.6.2) |
| [python3-pyrefly](packages/python3-pyrefly) | 1.5.0 | 1.5.3 | [release](https://github.com/pyrefly-org/pyrefly/releases/tag/1.5.3) |
| [python3-ruff](packages/python3-ruff) | 0.17.6 | 0.17.8 | [release](https://github.com/astral-sh/ruff/releases/tag/0.17.8) |
| [python3-uv](packages/python3-uv) | 0.13.9 | 0.14.0 | [release](https://github.com/astral-sh/uv/releases/tag/0.14.0) |
| [qt6-style-kvantum](packages/qt6-style-kvantum) | 1.1.3 | 1.1.9 | [release](https://github.com/tsujan/Kvantum/releases/tag/V1.1.9) |
| [quarto-deb](packages/quarto-deb) | 1.9.38 | 1.11.10 | [release](https://github.com/quarto-dev/quarto-cli/releases/tag/v1.11.10) |
| [r2modman-deb](packages/r2modman-deb) | 3.2.18 | 3.2.23 | [release](https://github.com/ebkr/r2modmanPlus/releases/tag/v3.2.23) |
| [rambox-app](packages/rambox-app) | 2.6.3 | 3.2.0 | [release](https://github.com/ramboxapp/download/releases/tag/v3.2.0) |
| [rambox-deb](packages/rambox-deb) | 2.6.3 | 3.2.0 | [release](https://github.com/ramboxapp/download/releases/tag/v3.2.0) |
| [restic-bin](packages/restic-bin) | 0.16.4 | 0.20.0 | [release](https://github.com/restic/restic/releases/tag/v0.20.0) |
| [resticprofile-bin](packages/resticprofile-bin) | 0.33.1 | 0.35.0 | [release](https://github.com/creativeprojects/resticprofile/releases/tag/v0.35.0) |
| [rio-wayland-deb](packages/rio-wayland-deb) | 0.0.36 | 0.6.1 | [release](https://github.com/raphamorim/rio/releases/tag/v0.6.1) |
| [rio-x11-deb](packages/rio-x11-deb) | 0.0.36 | 0.6.1 | [release](https://github.com/raphamorim/rio/releases/tag/v0.6.1) |
| [rofi](packages/rofi) | 2.0.0 | 2.1.2 | [release](https://github.com/davatorium/rofi/releases/tag/2.1.2) |
| [rofi-emoji](packages/rofi-emoji) | 3.5.0 | 4.2.0 | [release](https://github.com/Mange/rofi-emoji/releases/tag/v4.2.0) |
| [rofi-wayland](packages/rofi-wayland) | 2.0.0 | 2.1.2 | [release](https://github.com/davatorium/rofi/releases/tag/2.1.2) |
| [rofi-x11](packages/rofi-x11) | 2.0.0 | 2.1.2 | [release](https://github.com/davatorium/rofi/releases/tag/2.1.2) |
| [rojo-bin](packages/rojo-bin) | 7.6.1 | 7.8.1 | [release](https://github.com/rojo-rbx/rojo/releases/tag/v7.8.1) |
| [rosary-deb](packages/rosary-deb) | 2.0.3 | 2.0.6 | [release](https://github.com/RoseBlume/Rosary/releases/tag/v2.0.6) |
| [rpi-imager-app](packages/rpi-imager-app) | 1.9.4 | 2.1.0 | [release](https://github.com/raspberrypi/rpi-imager/releases/tag/v2.1.0) |
| [rust-motd-deb](packages/rust-motd-deb) | 1.0.1 | 2.1.2 | [release](https://github.com/rust-motd/rust-motd/releases/tag/v2.1.2) |
| [sarasa-gothic](packages/sarasa-gothic) | 1.0.39 | 1.0.44 | [release](https://github.com/be5invis/Sarasa-Gothic/releases/tag/v1.0.44) |
| [schildichat-deb](packages/schildichat-deb) | 1.11.30-sc.2 | 1.11.36-sc.3 | [release](https://github.com/SchildiChat/schildichat-desktop/releases/tag/v1.11.36-sc.3) |
| [scrcpy](packages/scrcpy) | 4.1 | 5.2 | [release](https://github.com/Genymobile/scrcpy/releases/tag/v5.2) |
| [sesh-bin](packages/sesh-bin) | 2.28.0 | 2.40.0 | [release](https://github.com/joshmedeski/sesh/releases/tag/v2.40.0) |
| [shellcheck-bin](packages/shellcheck-bin) | 0.11.0 | 0.12.0 | [release](https://github.com/koalaman/shellcheck/releases/tag/v0.12.0) |
| [shfmt-bin](packages/shfmt-bin) | 3.13.1 | 3.15.0 | [release](https://github.com/mvdan/sh/releases/tag/v3.15.0) |
| [sidequest-bin](packages/sidequest-bin) | 0.10.42 | 1.5.0 | [release](https://github.com/SideQuestVR/SideQuest/releases/tag/v1.5.0) |
| [simplex-desktop-app](packages/simplex-desktop-app) | 6.3.5 | 7.1.10 | [release](https://github.com/simplex-chat/simplex-chat/releases/tag/v7.1.10) |
| [skrepka-deb](packages/skrepka-deb) | 0.5.1 | 0.5.2 | [release](https://github.com/psoldunov/skrepka/releases/tag/v0.5.2) |
| [sleek-deb](packages/sleek-deb) | 2.0.14 | 2.3.0 | [release](https://github.com/ransome1/sleek/releases/tag/v2.3.0) |
| [sleepy-launcher-bin](packages/sleepy-launcher-bin) | 1.6.2 | 1.9.4 | [release](https://github.com/an-anime-team/sleepy-launcher/releases/tag/1.9.4) |
| [smplayer-deb](packages/smplayer-deb) | 25.6.0 | 26.8.29 | [release](https://github.com/smplayer-dev/smplayer/releases/tag/v26.8.29) |
| [sniffnet-deb](packages/sniffnet-deb) | 1.5.0 | 1.6.0 | [release](https://github.com/GyulyVGC/sniffnet/releases/tag/v1.6.0) |
| [soar](packages/soar) | 0.13.0 | 0.15.0 | [release](https://github.com/pkgforge/soar/releases/tag/v0.15.0) |
| [starship-bin](packages/starship-bin) | 1.27.0 | 1.28.1 | [release](https://github.com/starship/starship/releases/tag/v1.28.1) |
| [stellarium](packages/stellarium) | 25.4 | 26.4 | [release](https://github.com/Stellarium/stellarium/releases/tag/v26.4) |
| [syncthing-bin](packages/syncthing-bin) | 2.1.5 | 2.2.0 | [release](https://github.com/syncthing/syncthing/releases/tag/v2.2.0) |
| [tabby-deb](packages/tabby-deb) | 1.0.230 | 1.0.238 | [release](https://github.com/Eugeny/tabby/releases/tag/v1.0.238) |
| [tailscale](packages/tailscale) | 1.94.2 | 1.106.7 | [release](https://github.com/tailscale/tailscale/releases/tag/v1.106.7) |
| [talm-bin](packages/talm-bin) | 0.15.0 | 0.36.0 | [release](https://github.com/cozystack/talm/releases/tag/v0.36.0) |
| [talosctl-bin](packages/talosctl-bin) | 1.12.4 | 1.15.0 | [release](https://github.com/siderolabs/talos/releases/tag/v1.15.0) |
| [taskwarrior](packages/taskwarrior) | 3.4.2 | 3.6.0 | [release](https://github.com/GothenburgBitFactory/taskwarrior/releases/tag/v3.6.0) |
| [teams-for-linux-deb](packages/teams-for-linux-deb) | 2.36.0 | 2.37.0 | [release](https://github.com/IsmaelMartinez/teams-for-linux/releases/tag/v2.37.0) |
| [tela-circle-icon-theme](packages/tela-circle-icon-theme) | 2025-02-10 | 2026-07-07 | [release](https://github.com/vinceliuice/Tela-circle-icon-theme/releases/tag/2026-07-07) |
| [telegram-bin](packages/telegram-bin) | 6.5.1 | 7.6.0 | [release](https://github.com/telegramdesktop/tdesktop/releases/tag/v7.6.0) |
| [temurin-21-jdk](packages/temurin-21-jdk) | 21.0.10.u7 | 21.0.13.1+2 | [release](https://github.com/adoptium/temurin21-binaries/releases/tag/jdk-21.0.13.1%2B2) |
| [texstudio-app](packages/texstudio-app) | 4.9.2 | 4.9.10 | [release](https://github.com/texstudio-org/texstudio/releases/tag/4.9.10) |
| [tgpt-bin](packages/tgpt-bin) | 2.7.3 | 2.17.0 | [release](https://github.com/aandrew-me/tgpt/releases/tag/v2.17.0) |
| [the-honkers-railway-launcher-bin](packages/the-honkers-railway-launcher-bin) | 1.14.4 | 1.15.3 | [release](https://github.com/an-anime-team/the-honkers-railway-launcher/releases/tag/1.15.3) |
| [thorium-arm64-deb](packages/thorium-arm64-deb) | 128.0.6613.194 | 159.0.8154.74 | [release](https://github.com/Alex313031/Thorium-Raspi/releases/tag/M159.0.8154.74) |
| [thorium-deb](packages/thorium-deb) | 138.0.7204.303 | 159.0.8154.74 | [release](https://github.com/Alex313031/thorium/releases/tag/M159.0.8154.74) |
| [thrive-deb](packages/thrive-deb) | 1.3.2 | 2.4.0 | [release](https://github.com/Revolutionary-Games/Thrive-Launcher/releases/tag/v2.4.0) |
| [tidal-hifi-bin](packages/tidal-hifi-bin) | 6.1.0 | 9.1.0 | [release](https://github.com/Mastermindzh/tidal-hifi/releases/tag/9.1.0) |
| [tmux](packages/tmux) | 3.8 | 3.8b | [release](https://github.com/tmux/tmux/releases/tag/3.8b) |
| [topgrade-bin](packages/topgrade-bin) | 16.0.4 | 18.0.0 | [release](https://github.com/topgrade-rs/topgrade/releases/tag/v18.0.0) |
| [topgrade-musl-bin](packages/topgrade-musl-bin) | 16.0.4 | 18.0.0 | [release](https://github.com/topgrade-rs/topgrade/releases/tag/v18.0.0) |
| [tree-sitter-cli-bin](packages/tree-sitter-cli-bin) | 0.27.2 | 0.27.3 | [release](https://github.com/tree-sitter/tree-sitter/releases/tag/v0.27.3) |
| [truckersmp-cli](packages/truckersmp-cli) | 0.10.2.1 | 0.11.0 | [release](https://github.com/truckersmp-cli/truckersmp-cli/releases/tag/0.11.0) |
| [tuckr](packages/tuckr) | 0.11.0 | 0.13.1 | [release](https://github.com/RaphGL/Tuckr/releases/tag/0.13.1) |
| [typescript](packages/typescript) | 5.8.3 | 7.1.2 | [release](https://github.com/microsoft/TypeScript/releases/tag/v7.1.2) |
| [typst-bin](packages/typst-bin) | 0.14.2 | 0.15.1 | [release](https://github.com/typst/typst/releases/tag/v0.15.1) |
| [ungoogled-chromium-bin](packages/ungoogled-chromium-bin) | 138.0.7204.100-1 | 159.0.8154.112-1 | [release](https://github.com/ungoogled-software/ungoogled-chromium-portablelinux/releases/tag/159.0.8154.112-1) |
| [ungoogled-chromium-deb](packages/ungoogled-chromium-deb) | 131.0.6778.204-stable1 | 159.0.8154.112-1 | [release](https://github.com/berkley4/ungoogled-chromium-debian/releases/tag/159.0.8154.112-1) |
| [uskmaker-deb](packages/uskmaker-deb) | 2.1.0 | 2.20.0 | [release](https://github.com/walterfr/UltraStarKaraokeMaker/releases/tag/v2.20.0) |
| [ventoy-bin](packages/ventoy-bin) | 1.1.10 | 1.1.19 | [release](https://github.com/ventoy/Ventoy/releases/tag/v1.1.19) |
| [vesktop-deb](packages/vesktop-deb) | 1.6.5 | 1.7.3 | [release](https://github.com/Vencord/Vesktop/releases/tag/v1.7.3) |
| [vinegar](packages/vinegar) | 1.9.1 | 1.9.4 | [release](https://github.com/vinegarhq/vinegar/releases/tag/v1.9.4) |
| [visualvm-bin](packages/visualvm-bin) | 2.2.1 | 2.2.2 | [release](https://github.com/oracle/visualvm/releases/tag/2.2.2) |
| [vscode-languageservers](packages/vscode-languageservers) | 1.99.3 | 1.151.1 | [release](https://github.com/microsoft/vscode/releases/tag/1.151.1) |
| [vscodium-bin](packages/vscodium-bin) | 1.97.2.25045 | 1.143.17232 | [release](https://github.com/VSCodium/vscodium/releases/tag/1.143.17232) |
| [vulkan-low-latency-layer](packages/vulkan-low-latency-layer) | 0.1.0 | 0.2.0 | [release](https://github.com/Korthos-Software/low_latency_layer/releases/tag/v0.2.0) |
| [walc-app](packages/walc-app) | 0.2.1 | 0.3.3 | [release](https://github.com/WAClient/WALC/releases/tag/v0.3.3) |
| [watchexec-bin](packages/watchexec-bin) | 2.4.1 | 2.10.0 | [release](https://github.com/watchexec/watchexec/releases/tag/v2.10.0) |
| [waydroid-deb](packages/waydroid-deb) | 1.5.4 | 1.6.1 | [release](https://github.com/jimed-rand/waydroid-archive/releases/tag/1.6.1) |
| [webcord-deb](packages/webcord-deb) | 4.12.1 | 5.0.3 | [release](https://github.com/SpacingBat3/WebCord/releases/tag/v5.0.3) |
| [wezterm-bin](packages/wezterm-bin) | 20230712-072601-f4abf8fd | 20240203-110809-5046fc22 | [release](https://github.com/wezterm/wezterm/releases/tag/20240203-110809-5046fc22) |
| [wgcf-bin](packages/wgcf-bin) | 2.2.30 | 2.3.1 | [release](https://github.com/ViRb3/wgcf/releases/tag/v2.3.1) |
| [whatsie](packages/whatsie) | 4.16.3 | 6.3.0 | [release](https://github.com/keshavbhatt/whatsie/releases/tag/v6.3.0) |
| [windscribe-deb](packages/windscribe-deb) | 2.23.11 | 2.26.9 | [release](https://github.com/Windscribe/Desktop-App/releases/tag/v2.26.9) |
| [xivlauncher-bin](packages/xivlauncher-bin) | 1.3.1 | 1.4.0 | [release](https://github.com/goatcorp/XIVLauncher.Core/releases/tag/1.4.0) |
| [xpadneo-dkms](packages/xpadneo-dkms) | 0.9.6 | 0.10.6 | [release](https://github.com/atar-axis/xpadneo/releases/tag/v0.10.6) |
| [xwayland-satellite](packages/xwayland-satellite) | 0.8.2 | 0.8.3 | [release](https://github.com/Supreeeme/xwayland-satellite/releases/tag/v0.8.3) |
| [yad](packages/yad) | 14.2 | 15.0 | [release](https://github.com/v1cont/yad/releases/tag/v15.0) |
| [youtube-music-deb](packages/youtube-music-deb) | 3.11.0 | 3.12.1 | [release](https://github.com/pear-devs/pear-desktop/releases/tag/v3.12.1) |
| [zen-browser-bin](packages/zen-browser-bin) | 1.26b | 1.28b | [release](https://github.com/zen-browser/desktop/releases/tag/1.28b) |
| [zettlr-deb](packages/zettlr-deb) | 4.2.0 | 4.11.1 | [release](https://github.com/Zettlr/Zettlr/releases/tag/v4.11.1) |
| [zinit](packages/zinit) | 3.14.0 | 3.17.2 | [release](https://github.com/zdharma-continuum/zinit/releases/tag/v3.17.2) |
| [zoxide-deb](packages/zoxide-deb) | 0.9.9 | 0.11.0 | [release](https://github.com/ajeetdsouza/zoxide/releases/tag/v0.11.0) |

_342 packages do not currently have a supported automatic release source. Add an override in .github/package-tracker.json to track them._
<!-- package-tracker:end -->

The tracker runs daily and after package metadata changes on master. It can also be started manually from Actions → Package release tracker → Run workflow.

Automatic detection currently supports GitHub Releases. Packages with non-GitHub sources, ambiguous source repositories, or upstreams without GitHub Releases are counted as untracked rather than guessed. Add an override in .github/package-tracker.json to configure a package explicitly. The json provider accepts an API endpoint, a dot-separated version_path, and an optional release_url_path. The github-tags provider can be used for repositories that publish version tags without GitHub Releases. Packages ending in -git are skipped by default.

Example JSON-provider override:

~~~json
{
  "some-package": {
    "provider": "json",
    "endpoint": "https://example.org/api/releases/latest",
    "version_path": "release.version",
    "release_url_path": "release.url"
  }
}
~~~

If a network request or version comparison fails, the workflow stops without replacing the previous report.

## License

Pacstall programs are licensed under the MIT License.

> [!NOTE]
> MIT license does not apply to the packages built by Pacstall, merely to the
> files in this repository (the pacscripts, GitHub Action workflows,
> documentation, etc.). It also might not apply to patches included in pacscripts,
> which may be derivative works of the packages to which they apply. The
> aforementioned artifacts are all covered by the licenses of the respective
> packages.

## Stats

<p align="center"><img alt="Repobeats analytics image" src="https://repobeats.axiom.co/api/embed/6339f9352d6dc27063ee90400da619442ee5143b.svg" /></p>
