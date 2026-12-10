# EchoFlow website brief

This is the complete brief for building the EchoFlow marketing website. It's written to hand to a person or an AI agent as-is. Everything you need is here or in the files it points to; if something isn't covered, choose the simpler option and note it in your summary.

## 1. The product in one paragraph

EchoFlow is a free, open-source desktop app that controls Soundcore headphones and earbuds from the macOS menu bar or the Windows and Linux system tray. In one click you can switch noise cancelling, transparency or normal mode, change EQ presets, toggle sound effects and gaming mode, and see battery for each earbud and the case. It supports over 40 Soundcore models, needs no account, collects no data and updates itself. It's a native Rust app (not Electron). Current version: 1.0.0.

- Repository: https://github.com/PsyChoDev14/EchoFlow
- Licence: GPL-3.0-or-later
- Maker: PsyChoDev14 (independent; not affiliated with Soundcore or Anker)

## 2. Goals

1. **Get the right download in one click.** The visitor's operating system is detected and the main button downloads the right file.
2. **Show what it does in five seconds.** The hero shows the app window and the one-line promise.
3. **Earn trust.** Make privacy, open source and the independent status clear, and explain the macOS first-launch step before people hit it.
4. **Help people check compatibility.** A searchable list of supported models.

Success: a visitor on any OS can understand the product, confirm their model is supported and download the right file without leaving the home page.

## 3. Audience

People who own Soundcore earbuds or headphones and wear them at a computer: students, remote workers, gamers. They're comfortable installing apps but not necessarily technical. Many will arrive from searches like "Soundcore app for Mac" or "Soundcore PC app", or from Reddit.

## 4. Site structure

One long home page plus three small pages.

| Path | Page |
|------|------|
| `/` | Home (all main sections below) |
| `/download` | All downloads and install steps per OS |
| `/devices` | Full searchable supported-devices list |
| `/privacy` | Short privacy statement |
| `404` | Friendly not-found page linking home |

Top navigation: logo + "EchoFlow" (left); Features, Devices, Download, GitHub (right). On mobile, collapse to a menu button. Keep the nav fixed with a translucent, blurred background.

## 5. Home page, section by section

Use this copy. Light edits for fit are fine; keep the meaning and the facts.

### 5.1 Hero

- Eyebrow (small caps, cyan): `FREE · OPEN SOURCE · MAC · WINDOWS · LINUX`
- Headline: **Your Soundcore headphones, one click away.**
- Subhead: *Switch noise cancelling, tune the EQ and check battery from your menu bar or system tray, without picking up your phone.*
- Primary button: **Download for macOS** / **Download for Windows** / **Download for Linux**, depending on the detected OS (see section 7). Under it, small text: `v1.0.0 · Free · Other platforms` where "Other platforms" links to `/download`.
- Secondary button (ghost style): **View on GitHub**.
- Visual: the app window screenshot (`assets/screenshots/control.png`) floating at a slight angle over a soft blue glow, with a fake menu bar strip above it to show where the app lives. Don't show the window full-screen; it's a small popover-style window (400 × 560 points).

### 5.2 Three quick benefits (cards in a row; stack on mobile)

1. **One click** — Noise cancelling, transparency or normal, straight from the menu bar.
2. **Your sound, your way** — Built-in and custom EQ presets, per device or for all of them.
3. **Battery at a glance** — Left, right and case, as soon as your earbuds connect.

### 5.3 Feature grid (6 items, icon + title + one sentence)

- **40+ Soundcore models** — Liberty, Space, Life, Motion, Sleep and the P, R and Q series. Detected automatically when they connect.
- **Sound effects and gaming mode** — On every model that supports them.
- **Stays out of the way** — Lives in the menu bar or tray, starts at login if you want, tells you when your headphones connect.
- **Updates itself** — New versions install quietly in the background on macOS and Windows.
- **Native and light** — Written in Rust with a native interface. No Electron, no browser engine.
- **Free and open source** — GPL-3.0. Read the code, file issues, contribute.

### 5.4 Screenshots

A horizontal gallery (snap scrolling on mobile) of the four screenshots with captions:

- `control.png` — "Noise cancelling, battery and sound settings, one click away."
- `devices.png` — "All your Soundcore devices in one place."
- `settings.png` — "Start at login, notifications and automatic updates."
- `about.png` — "Free and open source."

Use `control.png` as the hero image too: it's the screen people will use most.

### 5.5 Privacy

- Heading: **Private by design**
- Body: *No account, no sign-in, no analytics. EchoFlow talks to your headphones over Bluetooth, on your own computer. The only internet requests are the update check to GitHub and product photos from Soundcore's image server.*
- Three small ticks: No account · No tracking · Settings stay on your computer

### 5.6 Supported devices teaser

- Heading: **Works with your Soundcore**
- A chip cloud of 12 popular models (Liberty 4 NC, Liberty 5, Space One, Space One Pro, Space Q45, Life Q30, Life Q35, P40i, P30i, R50i, Liberty 4 Pro, Sleep A30) and a link **See all 40+ models →** to `/devices`.
- One line: *Model not listed? EchoFlow's Protocol Lab records an encrypted report you can send us to add it.*, linking to `https://github.com/PsyChoDev14/EchoFlow/issues/new`.

### 5.7 How it works (3 steps)

1. **Pair** your headphones in your computer's Bluetooth settings, as usual.
2. **Open EchoFlow.** It appears in your menu bar or system tray.
3. **Click and change.** Every change goes to your headphones instantly.

### 5.8 FAQ (accordion)

- **Do I still need the Soundcore app?** Not for everyday control. Keep the phone app for firmware updates and account features.
- **Does it change my settings when I connect?** No. EchoFlow only reads your headphones' settings on connect. It sends a change only when you make one.
- **Why does my Mac say it can't open EchoFlow?** EchoFlow isn't notarized by Apple yet. Open it once, then go to System Settings → Privacy & Security and click Open Anyway. You only do this once.
- **Windows says the app is unrecognized.** Click More info → Run anyway. This happens with new apps that aren't code-signed yet.
- **Is EchoFlow made by Soundcore?** No. It's an independent open-source project and isn't affiliated with Anker or Soundcore.
- **Is it really free?** Yes. Free and open source under GPL-3.0.

### 5.9 Final call to action

- Heading: **Leave your phone in your pocket.**
- Same OS-aware download button as the hero, plus "Other platforms".

### 5.10 Footer

- Left: icon + "EchoFlow" + `© 2026 PsyChoDev14 · GPL-3.0`.
- Links: GitHub, Releases, Report an issue, Privacy, Credits (anchor).
- Legal line (required, small, muted): *EchoFlow is an independent project and isn't affiliated with, endorsed by or sponsored by Anker Innovations or Soundcore. Soundcore and product names are trademarks of their respective owners.*
- Credits line: *Based on SoundCore-Desktop by pamod-madubashana and built on OpenSCQ30.* Link both: https://github.com/pamod-madubashana/SoundCore-Desktop and https://github.com/Oppzippy/OpenSCQ30.

## 6. Other pages

### `/download`

A card per platform with the file, a one-line requirement and install steps.

| Platform | File | Requirement | Steps |
|----------|------|-------------|-------|
| macOS | `Echoflow-macOS.dmg` | macOS 12 or later, Apple silicon or Intel | Open the DMG, drag EchoFlow to Applications, open it once, then System Settings → Privacy & Security → Open Anyway. Allow Bluetooth when asked. |
| Windows installer | `Echoflow-x64-setup.exe` | Windows 10 or 11, 64-bit | Run the installer. If SmartScreen appears, More info → Run anyway. |
| Windows portable | `Echoflow.exe` | Windows 10 or 11, 64-bit | Put it anywhere and run it. Nothing to install. |
| Linux .deb | `Echoflow-amd64.deb` | Debian, Ubuntu, Mint (x86_64, glibc 2.39+) | `sudo apt install ./Echoflow-amd64.deb` |
| Linux .rpm | `Echoflow-x86_64.rpm` | Fedora, openSUSE (x86_64) | `sudo dnf install ./Echoflow-x86_64.rpm` |

Under the cards: "Looking for older versions or release notes?" → `https://github.com/PsyChoDev14/EchoFlow/releases`. Mention: "EchoFlow updates itself on macOS and Windows. On Linux, update with your package manager."

### `/devices`

A search box filtering a table of every model (name + model ID). The source of truth is the "Supported devices" table in the repository's `README.md`; copy it into a JSON file in the site (`devices.json`, fields `name` and `id`) and render from that. Show a count ("42 models"). Empty search state: "No match. Your model might still work; send us a Protocol Lab report." with the issues link.

### `/privacy`

Plain, short page:

- EchoFlow doesn't have accounts and doesn't collect analytics or personal data.
- The app makes two kinds of internet request: checking GitHub for updates (api.github.com and github.com), and loading product photos from Soundcore's image CDN. These requests include your IP address, as any web request does, and are subject to GitHub's and Amazon CloudFront's privacy policies.
- Settings are stored in a local file on your computer.
- Protocol Lab reports are encrypted on your computer and are only shared if you choose to post them.
- This website: if you add analytics, use a cookie-free, privacy-friendly option (e.g. Plausible or none) and say so here. Default: no analytics and no cookies.

## 7. Download button logic

Use the GitHub "latest release" redirect URLs; they always point to the newest version, so the site never needs editing for a release:

```
https://github.com/PsyChoDev14/EchoFlow/releases/latest/download/Echoflow-macOS.dmg
https://github.com/PsyChoDev14/EchoFlow/releases/latest/download/Echoflow-x64-setup.exe
https://github.com/PsyChoDev14/EchoFlow/releases/latest/download/Echoflow.exe
https://github.com/PsyChoDev14/EchoFlow/releases/latest/download/Echoflow-amd64.deb
https://github.com/PsyChoDev14/EchoFlow/releases/latest/download/Echoflow-x86_64.rpm
```

Note the file names keep a lower-case "f" (`Echoflow-…`); don't "fix" them, or the links break.

OS detection (client-side, progressive enhancement):

- Use `navigator.userAgentData.platform` when available, else `navigator.userAgent`.
- `mac` → macOS DMG (one universal file; no chip detection needed).
- `win` → Windows installer.
- `linux` (not Android) → link to `/download#linux`, since the visitor must choose deb or rpm.
- iOS, Android, unknown → the button reads **Download** and goes to `/download`, with a note: "EchoFlow is a desktop app for Mac, Windows and Linux."
- Without JavaScript, the button links to `/download`.

Version label: fetch `https://api.github.com/repos/PsyChoDev14/EchoFlow/releases/latest` once on load and show `tag_name` (e.g. "v1.0.0"). If the request fails (offline or rate-limited), show nothing rather than an error. Optionally cache it in `sessionStorage`. Prefer fetching it at build time if the site has a build step.

## 8. Visual identity

The site should look like the app: dark navy, glowing blue, soft glass cards, rounded corners. Dark theme only (the app is dark-only); it's fine to skip a light theme.

### Colours

| Token | Value | Use |
|-------|-------|-----|
| `--bg-top` | `#101628` | Page background, top of gradient |
| `--bg-bottom` | `#080B16` | Page background, bottom of gradient |
| `--brand` | `#3D7BFF` | Primary buttons, links, active states |
| `--brand-end` | `#2BC8FF` | Cyan end of gradients, eyebrows |
| `--brand-soft` | `#8FC2FF` | Secondary accent, hover text |
| `--indigo` | `#4B4BFF` | Third gradient stop, glows |
| `--accent-gradient` | `linear-gradient(135deg, #2F6BFF, #2BC8FF)` | Primary button fill, highlights |
| `--fg` | `#F2F5FB` | Main text |
| `--muted` | `#93A0B8` | Secondary text |
| `--muted-dim` | `rgba(147,160,184,.6)` | Tertiary text, captions |
| `--surface` | `rgba(255,255,255,.05)` | Cards |
| `--surface-hover` | `rgba(255,255,255,.09)` | Card hover |
| `--border` | `rgba(255,255,255,.07)` | Hairlines |
| `--border-strong` | `rgba(255,255,255,.18)` | Focus / emphasized borders |
| `--success` | `#3DDC97` | "Connected" dots, ticks |
| `--danger` | `#FF6B6B` | Errors only |

Background: a vertical gradient from `--bg-top` to `--bg-bottom`, with three large, blurred radial glows near the top of the hero: cyan `#2BC8FF` at about 26% opacity (left), blue `#2F6BFF` at about 34% (centre) and indigo `#4B4BFF` at about 30% (right). Keep them subtle and behind content.

### Shape and depth

- Card radius 20–22 px; buttons and chips fully rounded (pill).
- Cards: `--surface` fill, 1 px `--border`, optional `backdrop-filter: blur(16px)`.
- Primary button: `--accent-gradient` fill, white text, shadow `0 6px 24px rgba(47,107,255,.4)`; on hover lift 1–2 px and brighten.
- Secondary button: transparent with 1 px `--border-strong`, `--fg` text.
- Screenshots: radius matching the app window (about 28 px at display size), shadow `0 30px 80px rgba(0,0,0,.5)` plus a faint blue glow.

### Typography

- Font: Inter (self-host or Google Fonts), falling back to `system-ui, -apple-system, "Segoe UI", sans-serif`.
- Headline: 56–64 px desktop / 36–40 px mobile, weight 700, letter-spacing −0.02em.
- Section titles: 32–40 px, 700.
- Body: 17–18 px, line height 1.6, `--muted`.
- Eyebrows: 12–13 px, weight 600, letter-spacing 0.12em, uppercase, `--brand-end`.

### Logo and icon

- The icon is a rounded square with a diagonal gradient (`#2BC8FF` → `#2F6BFF` → `#4B4BFF`), a white dot and three white arcs fading out (100%, 78%, 55% opacity), like sound flowing outwards.
- Use `assets/icon.svg` (vector) for the nav and footer, and `assets/icon-1024.png` for social images and the favicon source.
- Wordmark: "EchoFlow" set in Inter 700 next to the icon. There's no separate logotype file; set it in text.
- Don't recolour, stretch or add effects to the icon.

### Motion

- Gentle fade-and-rise on scroll (opacity 0 → 1, 12 px upward, 400 ms, ease-out), once per element.
- Optional: the hero glows drift very slowly (20–30 s loops).
- Respect `prefers-reduced-motion`: disable all of the above.

### Imagery rules

- Only use real EchoFlow screenshots from `assets/screenshots/`. Never invent UI.
- Don't use Soundcore's logo, product photos or brand imagery on the site.
- Generic illustrations of earbuds or sound waves are fine if they match the palette.

## 9. Assets

All in the repository. Use the raw URLs or copy them into the site.

| Asset | Path | Raw URL |
|-------|------|---------|
| Icon (vector) | `assets/icon.svg` | https://raw.githubusercontent.com/PsyChoDev14/EchoFlow/main/assets/icon.svg |
| Icon 1024 px | `assets/icon-1024.png` | https://raw.githubusercontent.com/PsyChoDev14/EchoFlow/main/assets/icon-1024.png |
| Icon sizes | `assets/icons/` | (32, 64, 128, 256 px and more) |
| Screenshot: control | `assets/screenshots/control.png` | https://raw.githubusercontent.com/PsyChoDev14/EchoFlow/main/assets/screenshots/control.png |
| Screenshot: devices | `assets/screenshots/devices.png` | https://raw.githubusercontent.com/PsyChoDev14/EchoFlow/main/assets/screenshots/devices.png |
| Screenshot: settings | `assets/screenshots/settings.png` | https://raw.githubusercontent.com/PsyChoDev14/EchoFlow/main/assets/screenshots/settings.png |
| Screenshot: about | `assets/screenshots/about.png` | https://raw.githubusercontent.com/PsyChoDev14/EchoFlow/main/assets/screenshots/about.png |
| Device list | `README.md` "Supported devices" | — |
| Marketing copy | `docs/marketing.md` | — |

Screenshots are 800 × 1120 px (2× retina of a 400 × 560 window) with transparent rounded corners. Display them at 400 px wide or smaller.

## 10. SEO and sharing

- `<title>`: `EchoFlow — Soundcore headphone controls for Mac, Windows and Linux`
- Meta description: `Control your Soundcore headphones from your menu bar or system tray. Noise cancelling, EQ and battery in one click. Free and open source.`
- Open Graph / Twitter card image: 1200 × 630, navy background with the glow, the icon, the headline and the devices screenshot. Create it as `og.png`.
- Favicon set from `icon-1024.png`: 32 px PNG, 180 px Apple touch icon, and the SVG.
- Use one `<h1>` (the hero headline) and descriptive `alt` text on every image.
- Add JSON-LD `SoftwareApplication`: name EchoFlow, operatingSystem "macOS, Windows, Linux", applicationCategory "UtilitiesApplication", offers price 0, license GPL-3.0, downloadUrl the releases page.
- Include `sitemap.xml` and `robots.txt`.
- Keywords to work in naturally (no stuffing): Soundcore app for Mac, Soundcore PC app, Soundcore desktop, Soundcore EQ on computer, control Soundcore earbuds from Mac.

## 11. Technical requirements

- **Static site.** Plain HTML/CSS/JS or a static generator (Astro recommended). No server, no database, no CMS.
- **Hosting:** GitHub Pages from this repository (a `site/` folder or a separate `gh-pages` branch, deployed by a GitHub Actions workflow). Default URL: `https://psychodev14.github.io/EchoFlow/`, so asset and link paths must work under the `/EchoFlow/` base path. A custom domain can be added later.
- **Performance:** Lighthouse 95+ for performance, accessibility, best practices and SEO on mobile. Total JS under 30 KB gzipped. Images in WebP/AVIF with PNG fallback, lazy-loaded below the fold, with explicit width and height.
- **Responsive:** 360 px to 1440 px+. Test at 375, 768, 1024 and 1440.
- **Accessibility:** WCAG 2.1 AA contrast (check `--muted` on `--bg-bottom` for body text; use `--fg` where contrast falls short), visible focus rings in `--brand`, full keyboard navigation, accessible accordion (`button` + `aria-expanded`), a skip link, `lang="en"`.
- **No cookies, no trackers, no third-party embeds** by default. If you load Google Fonts, prefer self-hosting the font files.
- **No hard-coded version numbers** except as a fallback; use the GitHub API or build-time fetch from section 7.

## 12. Things the site must not do

- Imply EchoFlow is official, endorsed or made by Soundcore or Anker.
- Use Soundcore logos, product photos or trademarked imagery.
- Claim firmware updates, support for every Soundcore device, Apple notarization or code signing.
- Show invented screenshots or invented download counts, ratings or testimonials.
- Rename the download files.

## 13. Acceptance checklist

- [ ] Home page has every section in section 5, in that order.
- [ ] Download button picks the right file on macOS and Windows, links to `/download` elsewhere and without JavaScript.
- [ ] All five download URLs resolve (after the first release is published).
- [ ] Version label shows the latest tag, and nothing breaks when the API call fails.
- [ ] `/devices` search filters the full list and shows a count.
- [ ] Footer has the non-affiliation line and credits.
- [ ] Colours, radius and fonts match section 8.
- [ ] Lighthouse mobile scores are 95+ in all four categories.
- [ ] Works under the `/EchoFlow/` base path on GitHub Pages.
- [ ] `prefers-reduced-motion` turns off animations.
- [ ] Deployed by a GitHub Actions workflow on push to `main`.

## 14. Deliverables

1. Site source in `site/` in this repository.
2. `.github/workflows/pages.yml` that builds and deploys to GitHub Pages on pushes that change `site/**`.
3. `og.png` social image and favicon set.
4. A short `site/README.md` explaining how to run it locally and how to update the device list.
