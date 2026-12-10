<div align="center">

<img src="assets/icon-1024.png" width="128" alt="EchoFlow icon">

# EchoFlow

**Your Soundcore headphones, one click away.**

Switch noise cancelling, tune the EQ and check battery from your menu bar or system tray, without picking up your phone.

<a href="https://github.com/PsyChoDev14/EchoFlow/releases/latest"><img src="https://img.shields.io/github/v/release/PsyChoDev14/EchoFlow?display_name=tag&color=3d7bff" alt="Latest release"></a>
<img src="https://img.shields.io/badge/macOS-Apple%20silicon%20%2B%20Intel-3d7bff?logo=apple&logoColor=white" alt="macOS">
<img src="https://img.shields.io/badge/Windows-10%20%2F%2011-3d7bff?logo=windows&logoColor=white" alt="Windows">
<img src="https://img.shields.io/badge/Linux-deb%20%2B%20rpm-3d7bff?logo=linux&logoColor=white" alt="Linux">
<a href="LICENSE"><img src="https://img.shields.io/badge/license-GPL--3.0-2bc8ff" alt="GPL-3.0"></a>
<a href="https://github.com/PsyChoDev14/EchoFlow/releases/latest"><img src="https://img.shields.io/github/downloads/PsyChoDev14/EchoFlow/total?color=2bc8ff&label=downloads" alt="Downloads"></a>

<br><br>

<a href="https://github.com/PsyChoDev14/EchoFlow/releases/latest/download/Echoflow-macOS.dmg"><b>Download for macOS</b></a> ·
<a href="https://github.com/PsyChoDev14/EchoFlow/releases/latest/download/Echoflow-x64-setup.exe"><b>Download for Windows</b></a> ·
<a href="#download"><b>Linux & other downloads</b></a>

<br><br>

<img src="assets/screenshots/control.png" width="260" alt="Noise cancelling, battery and sound controls">
<img src="assets/screenshots/devices.png" width="260" alt="Your devices">
<img src="assets/screenshots/settings.png" width="260" alt="Settings">

</div>

## Why EchoFlow

The Soundcore phone app is fine when your phone is in your hand. At your desk, it's one more thing to unlock. EchoFlow puts the controls you actually reach for next to the clock: one click, change it, back to work.

- **Noise cancelling in one click.** Flip between noise cancelling, transparency and normal from the menu bar.
- **EQ that sticks.** Pick a built-in preset or make your own, per device or for all of them.
- **Battery at a glance.** Left, right and case, as soon as your earbuds connect.
- **Sound effects and gaming mode** wherever your model supports them.
- **Every Soundcore device you own.** Paired devices are listed and detected automatically when they connect.
- **Stays out of the way.** It lives in the menu bar or system tray, starts at login if you want it to, and tells you when your headphones connect.
- **Updates itself.** New versions install quietly in the background on macOS and Windows.

## Private by design

No account, no sign-in, no analytics. EchoFlow talks to your headphones over Bluetooth, on your own computer. The only internet requests are the update check to GitHub and product photos from Soundcore's image server. Your settings are a plain text file on your computer.

## Native, not a web page

EchoFlow is written in Rust with a GPU-rendered native interface. There's no Electron and no browser engine running in the background.

## Download

| Platform | Download |
|----------|----------|
| macOS 12+ (Apple silicon and Intel) | [Echoflow-macOS.dmg](https://github.com/PsyChoDev14/EchoFlow/releases/latest/download/Echoflow-macOS.dmg) |
| Windows 10/11, installer | [Echoflow-x64-setup.exe](https://github.com/PsyChoDev14/EchoFlow/releases/latest/download/Echoflow-x64-setup.exe) |
| Windows 10/11, portable | [Echoflow.exe](https://github.com/PsyChoDev14/EchoFlow/releases/latest/download/Echoflow.exe) |
| Linux (Debian, Ubuntu, Mint) | [Echoflow-amd64.deb](https://github.com/PsyChoDev14/EchoFlow/releases/latest/download/Echoflow-amd64.deb) |
| Linux (Fedora, openSUSE) | [Echoflow-x86_64.rpm](https://github.com/PsyChoDev14/EchoFlow/releases/latest/download/Echoflow-x86_64.rpm) |

**macOS first launch:** EchoFlow isn't notarized by Apple yet, so macOS blocks it the first time. Drag it to Applications, open it once, then go to **System Settings → Privacy & Security** and click **Open Anyway**. macOS then asks for Bluetooth access, which EchoFlow needs to talk to your headphones.

**Windows:** SmartScreen may warn that the app is unrecognized. Click **More info → Run anyway**.

## Getting started

1. Pair your headphones with your computer as usual, in your system's Bluetooth settings.
2. Open EchoFlow. It appears in the menu bar (macOS) or system tray (Windows, Linux).
3. Click the icon. Your headphones show up as soon as they connect.
4. Change anything; it's sent to your headphones right away.

Left-click the icon to show or hide EchoFlow; right-click it for the menu with **Quit**. Drag the handle at the top to move the window anywhere.

## Supported devices

EchoFlow supports over 40 Soundcore models across the Liberty, Space, Life, Motion, Sleep and P, R and Q series.

<details>
<summary>See the full list</summary>

| Device | Model ID |
|--------|----------|
| Soundcore A20i | `SoundcoreA3948` |
| Soundcore AeroClip | `SoundcoreA3388` |
| Soundcore C30i | `SoundcoreA3330` |
| Soundcore C50i | `SoundcoreD1101` |
| Soundcore Liberty 2 Pro | `SoundcoreA3909` |
| Soundcore Liberty 2 Pro+ | `SoundcoreA3930` |
| Soundcore Liberty 3 Pro | `SoundcoreA3952` |
| Soundcore Liberty 4 | `SoundcoreA3953` |
| Soundcore Liberty 4 NC | `SoundcoreA3947` |
| Soundcore Liberty 4 Pro | `SoundcoreA3954` |
| Soundcore Liberty 5 | `SoundcoreA3957` |
| Soundcore Liberty 5 Pro Max | `SoundcoreD1204` |
| Soundcore Liberty Air 2 Pro | `SoundcoreA3951` |
| Soundcore Life 2 Neo | `SoundcoreA3033` |
| Soundcore Life A2 NC | `SoundcoreA3935` |
| Soundcore Life Dot 2 NC | `SoundcoreA3931` |
| Soundcore Life Dot 2S | `SoundcoreA3926` |
| Soundcore Life Note 3 | `SoundcoreA3933` |
| Soundcore Life Note 3S | `SoundcoreA3945` |
| Soundcore Life P2 Mini | `SoundcoreA3944` |
| Soundcore Life P3 | `SoundcoreA3939` |
| Soundcore Life Q35 | `SoundcoreA3027` |
| Soundcore Life Tune | `SoundcoreA3029` |
| Soundcore Life Tune Pro | `SoundcoreA3030` |
| Soundcore Motion+ | `SoundcoreA3116` |
| Soundcore P20i / P25i / R50i | `SoundcoreA3949` |
| Soundcore P30i / R50i NC | `SoundcoreA3959` |
| Soundcore P31i | `SoundcoreD1202` |
| Soundcore P40i | `SoundcoreA3955` |
| Soundcore Q11i | `SoundcoreA3005` |
| Soundcore Q20i | `SoundcoreA3004` |
| Soundcore Q30 / Life Q30 | `SoundcoreA3028` |
| Soundcore R60i NC | `SoundcoreD1202C` |
| Soundcore Sleep A30 | `SoundcoreD1301` |
| Soundcore Space 2 | `SoundcoreD1402` |
| Soundcore Space A40 | `SoundcoreA3936` |
| Soundcore Space One | `SoundcoreA3035` |
| Soundcore Space One Pro | `SoundcoreA3062` |
| Soundcore Space Q45 | `SoundcoreA3040` |
| Soundcore Sport X20 | `SoundcoreA3968` |
| Soundcore V20i | `SoundcoreA3876` |
| Soundcore Vortex | `SoundcoreA3031` |

The model ID is the `model = "..."` value in `config.toml`.

</details>

**Device not listed?** Open **Settings → Protocol Lab**, record a minute of normal use and send the encrypted report as a GitHub issue. That recording is what's needed to add your model.

## Updates

On macOS and Windows, EchoFlow checks for a new version a minute after it starts and every 6 hours after that. When one is out and the window is closed, it downloads it, verifies its SHA-256 checksum, installs it and restarts in the background. Prefer to update by hand? Turn off **Settings → Install updates automatically**; an update button still appears when a new version is out. On Linux, update with your package manager.

## FAQ

**Do I still need the Soundcore app?** Not for everyday control. Keep the phone app for firmware updates and account features.

**Does EchoFlow change my settings when my headphones connect?** No. On connect it only reads your headphones' settings. It sends a change only when you make one.

**Where are my settings stored?** In a `config.toml` file. **Settings → Open config file** opens it. On macOS it's in `~/Library/Application Support/Echoflow/`.

**Is it free?** Yes, and open source under GPL-3.0.

## Build from source

You need the latest stable Rust and Git.

```bash
git clone --recurse-submodules https://github.com/PsyChoDev14/EchoFlow.git
cd EchoFlow
cargo run
```

Release builds:

```bash
cargo build --release                   # Windows / Linux binary
packaging/macos/bundle.sh               # macOS: Echoflow.app, .dmg and update .zip
packaging/macos/bundle.sh --universal   # macOS: Apple silicon + Intel (what releases ship)
```

On macOS, launch the bundle with `open target/release/Echoflow.app`. Running the binary directly from a terminal makes macOS block its Bluetooth access.

**Releasing:** bump `version` in `Cargo.toml` and push to `main`. The Release workflow builds every platform and publishes the GitHub release.

More docs live in [`docs/`](docs). Marketing copy is in [`docs/marketing.md`](docs/marketing.md) and the website brief in [`docs/website-brief.md`](docs/website-brief.md).

## Credits

EchoFlow is a modified fork of [SoundCore-Desktop](https://github.com/pamod-madubashana/SoundCore-Desktop) by pamod-madubashana, and is built on [OpenSCQ30](https://github.com/Oppzippy/OpenSCQ30) for Soundcore Bluetooth support. Licensed under [GPL-3.0-or-later](LICENSE), like the original.

EchoFlow is an independent project and isn't affiliated with, endorsed by or sponsored by Anker Innovations or Soundcore. Soundcore and product names are trademarks of their respective owners.
