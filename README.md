<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/studio/hero-en-dark.svg">
  <img src="assets/studio/hero-en-light.svg" width="1280" alt="Yiğit Yıldız — AI tools, research and useful software">
</picture>

**English** · [Türkçe](README.tr.md)

### Turning ideas into things you can use.

I build open tools for working with several AI models at once: see how much of your limits is left, send each task to the right model, watch your agents work, and get proper Turkish out of them. Everything here is free and open source.

<p>
<img src="https://img.shields.io/badge/license-MIT%20%C2%B7%20Apache--2.0-3c873a" alt="License: MIT (Kadran: MIT or Apache-2.0)">
<img src="https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Antigravity-d97757" alt="Works with Claude Code, Codex and Antigravity">
<img src="https://img.shields.io/badge/apps-Windows%2010%20%7C%2011-1c66b4" alt="Desktop apps: Windows 10 and 11">
<img src="https://img.shields.io/badge/docs-EN%20%7C%20TR-555" alt="Documentation in English and Turkish">
</p>

<p>
<a href="#projects"><img src="assets/studio/button-projects-en.svg" width="119" height="48" alt="Projects"></a>
<a href="#quick-install"><img src="assets/studio/button-install-en.svg" width="150" height="48" alt="Quick install"></a>
<a href="https://iamyigit.com"><img src="assets/studio/button-website-en.svg" width="144" height="48" alt="My website"></a>
</p>

## Projects

Each card opens the project and its guide.

| | |
|---|---|
| [![Kadran — Every AI limit on one dial.](assets/studio/kadran-en.svg)](https://github.com/yigityildiz0/kadran)<br>**[Kadran](https://github.com/yigityildiz0/kadran)** · [website](https://yigityildiz0.github.io/kadran/) | [![Orkestra — The right model and effort for every task.](assets/studio/orkestra-en.svg)](https://github.com/yigityildiz0/orkestra)<br>**[Orkestra](https://github.com/yigityildiz0/orkestra)** |
| [![Claude Usage Band — Limits, forecast and context above the prompt.](assets/studio/claude-usage-band-en.svg)](https://github.com/yigityildiz0/claude-usage-band)<br>**[Claude Usage Band](https://github.com/yigityildiz0/claude-usage-band)** | [![Claude Pixel Office — Watch your agents work at their desks.](assets/studio/claude-pixel-office-en.svg)](https://github.com/yigityildiz0/claude-pixel-office)<br>**[Claude Pixel Office](https://github.com/yigityildiz0/claude-pixel-office)** |
| [![Yörünge — A sun, rings and tiny crabs behind your chat.](assets/studio/yorunge-tema-en.svg)](https://github.com/yigityildiz0/yorunge-tema)<br>**[Yörünge](https://github.com/yigityildiz0/yorunge-tema)** | [![Türkçe Usta — Natural Turkish that follows TDK rules.](assets/studio/turkce-usta-en.svg)](https://github.com/yigityildiz0/turkce-usta)<br>**[Türkçe Usta](https://github.com/yigityildiz0/turkce-usta)** |
| [![BetterDiscord Launcher — A clearer path from diagnosis to repair.](assets/studio/betterdiscord-auto-repair-launcher-en.svg)](https://github.com/yigityildiz0/betterdiscord-auto-repair-launcher)<br>**[BetterDiscord Launcher](https://github.com/yigityildiz0/betterdiscord-auto-repair-launcher)** |  |

## How they fit together

Every project works on its own. Install Kadran as well and the others get live data from it: the usage band and Orkestra read the remaining limits, and Pixel Office seats agents running in other terminals. The usage band and Pixel Office share one auto-compact setting, so each chat has one threshold and one runner.

```mermaid
flowchart LR
  B["Kadran<br/>local quota service"] -->|"remaining limits"| U["Claude Usage Band"]
  B -->|"outside agents"| P["Claude Pixel Office"]
  B -->|"live quotas"| O["Orkestra"]
  O -->|"routes work to"| M["Claude · Codex · Antigravity"]
  U <-->|"one auto-compact setting"| P
  T["Türkçe Usta"] -.->|"works in any agent"| M
```

## Quick install

Download links always point to the latest release. The version badge opens that project's releases and their notes.

| Project | Latest | Runs on | Get it |
|---|---|---|---|
| **Kadran** | [![Kadran release](https://img.shields.io/github/v/release/yigityildiz0/kadran?label=)](https://github.com/yigityildiz0/kadran/releases/latest) | Windows 10/11 (x64, ARM64, x86) | [![Download Kadran for x64](https://img.shields.io/badge/Download-x64%20setup-1c66b4?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/yigityildiz0/kadran/releases/latest/download/Kadran-x64-setup.exe) [![Kadran website](https://img.shields.io/badge/Website-Kadran-1c66b4?style=for-the-badge)](https://yigityildiz0.github.io/kadran/)<br>ARM64, x86 and portable builds: [all files](https://github.com/yigityildiz0/kadran/releases/latest) |
| **Orkestra** | [![Orkestra release](https://img.shields.io/github/v/release/yigityildiz0/orkestra?label=)](https://github.com/yigityildiz0/orkestra/releases/latest) | Claude Code (+ Codex, Antigravity), Python 3.10+ | [![Download orkestra.zip](https://img.shields.io/badge/Download-orkestra.zip-6f42c1?style=for-the-badge)](https://github.com/yigityildiz0/orkestra/releases/latest/download/orkestra.zip)<br>Or clone it, then run `ork.py kur` ([steps](https://github.com/yigityildiz0/orkestra#install)) |
| **Claude Usage Band** | [![Usage band release](https://img.shields.io/github/v/release/yigityildiz0/claude-usage-band?label=)](https://github.com/yigityildiz0/claude-usage-band/releases/latest) | Claude Code | [![Download claude-usage-band.zip](https://img.shields.io/badge/Download-claude--usage--band.zip-d97757?style=for-the-badge)](https://github.com/yigityildiz0/claude-usage-band/releases/latest/download/claude-usage-band.zip)<br>`/plugin install kota-bandi --marketplace yigityildiz0/claude-usage-band` |
| **Claude Pixel Office** | [![Pixel Office release](https://img.shields.io/github/v/release/yigityildiz0/claude-pixel-office?label=)](https://github.com/yigityildiz0/claude-pixel-office/releases/latest) | Claude Code | [![Download claude-pixel-office.zip](https://img.shields.io/badge/Download-claude--pixel--office.zip-d97757?style=for-the-badge)](https://github.com/yigityildiz0/claude-pixel-office/releases/latest/download/claude-pixel-office.zip)<br>`/plugin install piksel-ofis --marketplace yigityildiz0/claude-pixel-office` |
| **Yörünge** | [![Yörünge plugin version](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fyigityildiz0%2Fyorunge-tema%2Fmain%2F.claude-plugin%2Fmarketplace.json&query=%24.plugins%5B0%5D.version&prefix=v&label=)](https://github.com/yigityildiz0/yorunge-tema) | Claude desktop app (Code tab) | [![Yörünge install guide](https://img.shields.io/badge/Install-guide-e3a008?style=for-the-badge)](https://github.com/yigityildiz0/yorunge-tema)<br>`claude plugin install yorunge-tema --marketplace yigityildiz0/yorunge-tema` |
| **Türkçe Usta** | [![Türkçe Usta release](https://img.shields.io/github/v/release/yigityildiz0/turkce-usta?label=)](https://github.com/yigityildiz0/turkce-usta/releases/latest) | Claude Code, Codex, Gemini CLI | [![Download turkce-usta.zip](https://img.shields.io/badge/Download-turkce--usta.zip-9A3B26?style=for-the-badge)](https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip) |
| **BetterDiscord Launcher** | [![BetterDiscord Launcher release](https://img.shields.io/github/v/release/yigityildiz0/betterdiscord-auto-repair-launcher?label=)](https://github.com/yigityildiz0/betterdiscord-auto-repair-launcher/releases/latest) | Windows 10/11 | [![Download the latest BetterDiscord Launcher release](https://img.shields.io/badge/Download-latest%20release-5865f2?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/yigityildiz0/betterdiscord-auto-repair-launcher/releases/latest)<br>Extract the ZIP, then run `Install.cmd` |

<details>
<summary><strong>Copy the install commands</strong></summary>

Inside Claude Code:

```text
/plugin install kota-bandi --marketplace yigityildiz0/claude-usage-band
/plugin install piksel-ofis --marketplace yigityildiz0/claude-pixel-office
```

In a terminal (macOS, Linux or Git Bash):

```sh
# Yörünge theme for the Claude desktop app
claude plugin install yorunge-tema --marketplace yigityildiz0/yorunge-tema

# Orkestra
git clone https://github.com/yigityildiz0/orkestra ~/.claude/skills/orkestra
python3 -I ~/.claude/skills/orkestra/scripts/ork.py kur

# Türkçe Usta for Claude Code
curl -L -o turkce-usta.zip https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip
unzip -o turkce-usta.zip -d ~/.claude/skills

# Türkçe Usta for Gemini CLI
gemini skills install https://github.com/yigityildiz0/turkce-usta
```

Windows PowerShell versions and the other options are in each project's README.

</details>

<details>
<summary><strong>Prefer to let your AI install it?</strong></summary>

Paste this into Claude Code, Codex or Antigravity and replace the project name:

```text
Install https://github.com/yigityildiz0/<project> on my computer. Read its README (and AGENTS.md if there is one) first, follow the steps for my system, then run the checks it lists and tell me the result.
```

</details>

<details>
<summary><strong>FAQ</strong></summary>

- **Do I need all of them?** No. Each project works alone; Kadran only adds live limit data to the others.
- **What do they cost?** Nothing. The AI services they work with have their own plans.
- **Windows warns me about Kadran or the BetterDiscord launcher.** Neither is code-signed yet, so SmartScreen may show a warning. Their READMEs explain how to check the SHA-256 first.
- **Which systems?** Kadran and the BetterDiscord launcher are Windows only. For the plugins and skills, each README lists what it was tested on.

</details>

<details>
<summary><strong>Uninstall</strong></summary>

```text
/plugin uninstall piksel-ofis
```

```sh
claude plugin uninstall kota-bandi@claude-usage-band
claude plugin uninstall yorunge-tema@yorunge
```

- **Orkestra:** delete `~/.claude/skills/orkestra` and `~/.claude/commands/orkestra-guncelle.md`. Delete `~/.orkestra` too if you want your rules and history gone.
- **BetterDiscord Launcher:** run `Uninstall.cmd` from the extracted folder.
- **Kadran:** see [docs/INSTALL.md](https://github.com/yigityildiz0/kadran/blob/main/docs/INSTALL.md). **Türkçe Usta:** see the uninstall steps in its README.

</details>

<details>
<summary><strong>Privacy</strong></summary>

Each project documents what it reads, writes and sends, in a privacy section or a `PRIVACY.md`. Orkestra keeps your personal files only in `~/.orkestra`. Kadran reads no secrets; API keys you choose to enter stay in Windows Credential Manager.

</details>

---

Free and open source; each repository states its license. Not affiliated with Anthropic, OpenAI or Google.

[Website](https://iamyigit.com) · [All repositories](https://github.com/yigityildiz0?tab=repositories) · [Profile source](https://github.com/yigityildiz0/yigityildiz0)
