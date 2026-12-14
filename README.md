<a id="english"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/studio/hero-en-dark.svg">
  <img src="assets/studio/hero-en-light.svg" width="1280" alt="Yiğit Yıldız — AI tools, research and useful software">
</picture>

**English** · [Türkçe](#turkce)

### Turning ideas into things you can use.

I build open tools for working with several AI models at once: see how much of your limits is left, send each task to the right model, watch your agents work, and get proper Turkish out of them. Everything here is free and open source.

<p>
<a href="#projects"><img src="assets/studio/button-projects-en.svg" width="119" height="48" alt="Projects"></a>
<a href="#quick-install"><img src="assets/studio/button-install-en.svg" width="150" height="48" alt="Quick install"></a>
<a href="https://iamyigit.com"><img src="assets/studio/button-website-en.svg" width="144" height="48" alt="My website"></a>
</p>

## Projects

Each card opens the project and its guide.

| | |
|---|---|
| [![Kadran — Every AI limit on one dial.](assets/studio/kadran-en.svg)](https://github.com/yigityildiz0/kadran)<br>**[Kadran](https://github.com/yigityildiz0/kadran)** | [![Orkestra — The right model and effort for every task.](assets/studio/orkestra-en.svg)](https://github.com/yigityildiz0/orkestra)<br>**[Orkestra](https://github.com/yigityildiz0/orkestra)** |
| [![Claude Usage Band — Limits, forecast and context above the prompt.](assets/studio/claude-usage-band-en.svg)](https://github.com/yigityildiz0/claude-usage-band)<br>**[Claude Usage Band](https://github.com/yigityildiz0/claude-usage-band)** | [![Claude Pixel Office — Watch your agents work at their desks.](assets/studio/claude-pixel-office-en.svg)](https://github.com/yigityildiz0/claude-pixel-office)<br>**[Claude Pixel Office](https://github.com/yigityildiz0/claude-pixel-office)** |
| [![Yörünge — A sun, rings and tiny crabs behind your chat.](assets/studio/yorunge-tema-en.svg)](https://github.com/yigityildiz0/yorunge-tema)<br>**[Yörünge](https://github.com/yigityildiz0/yorunge-tema)** | [![Türkçe Usta — Natural Turkish that follows TDK rules.](assets/studio/turkce-usta-en.svg)](https://github.com/yigityildiz0/turkce-usta)<br>**[Türkçe Usta](https://github.com/yigityildiz0/turkce-usta)** |
| [![BetterDiscord Launcher — A clearer path from diagnosis to repair.](assets/studio/betterdiscord-auto-repair-launcher-en.svg)](https://github.com/yigityildiz0/betterdiscord-auto-repair-launcher)<br>**[BetterDiscord Launcher](https://github.com/yigityildiz0/betterdiscord-auto-repair-launcher)** |  |

Also here: [iamyigit-site](https://github.com/yigityildiz0/iamyigit-site), a bilingual Next.js personal-site starter (Turkish and English, light and dark themes, tests).

## How they fit together

Every project works on its own. Install Kadran as well and the others get live data from it: the usage band and Orkestra read the remaining limits, and Pixel Office seats agents running in other terminals.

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

| Project | Works with | Install |
|---|---|---|
| **Kadran** | Windows 10/11 | Download the setup file from [Releases](https://github.com/yigityildiz0/kadran/releases/latest) |
| **Orkestra** | Claude Code (+ Codex, Antigravity) | Clone into `~/.claude/skills/orkestra`, then run `ork.py kur` ([steps](https://github.com/yigityildiz0/orkestra#install)) |
| **Claude Usage Band** | Claude Code | `/plugin install kota-bandi --marketplace yigityildiz0/claude-usage-band` |
| **Claude Pixel Office** | Claude Code | `/plugin install piksel-ofis --marketplace yigityildiz0/claude-pixel-office` |
| **Yörünge** | Claude desktop app (Code tab) | `claude plugin install yorunge-tema --marketplace yigityildiz0/yorunge-tema` |
| **Türkçe Usta** | Claude Code, Codex, Gemini CLI | Download [turkce-usta.zip](https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip) |
| **BetterDiscord Launcher** | Windows 10/11 | Download from [Releases](https://github.com/yigityildiz0/betterdiscord-auto-repair-launcher/releases/latest) |

<details>
<summary><strong>Prefer to let your AI install it?</strong></summary>

Paste this into Claude Code, Codex or Antigravity and replace the project name:

```text
Install https://github.com/yigityildiz0/<project> on my computer. Read its README and AGENTS.md first, follow the steps for my system, then run the checks it lists and tell me the result.
```

</details>

---

Free and open source; each repository states its license. Not affiliated with Anthropic, OpenAI or Google.

[Website](https://iamyigit.com) · [All repositories](https://github.com/yigityildiz0?tab=repositories) · [Profile source](https://github.com/yigityildiz0/yigityildiz0)

---

<a id="turkce"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/studio/hero-tr-dark.svg">
  <img src="assets/studio/hero-tr-light.svg" width="1280" alt="Yiğit Yıldız — yapay zekâ araçları, araştırma ve işe yarayan yazılım">
</picture>

[English](#english) · **Türkçe**

### Fikirleri işe yarayan şeylere dönüştürmek.

Birden çok yapay zekâ modeliyle aynı anda çalışmak için açık araçlar yapıyorum: limitlerinden ne kaldığını gör, her işi doğru modele gönder, ajanlarını çalışırken izle, Türkçeyi düzgün yazdır. Buradaki her şey ücretsiz ve açık kaynak.

<p>
<a href="#projeler"><img src="assets/studio/button-projects-tr.svg" width="115" height="48" alt="Projeler"></a>
<a href="#kurulum"><img src="assets/studio/button-install-tr.svg" width="118" height="48" alt="Kurulum"></a>
<a href="https://iamyigit.com"><img src="assets/studio/button-website-tr.svg" width="136" height="48" alt="Web sitem"></a>
</p>

## Projeler

Her kart projeyi ve rehberini açar.

| | |
|---|---|
| [![Kadran — Tüm YZ limitlerin tek kadranda.](assets/studio/kadran-tr.svg)](https://github.com/yigityildiz0/kadran/blob/main/README.tr.md)<br>**[Kadran](https://github.com/yigityildiz0/kadran/blob/main/README.tr.md)** | [![Orkestra — Her işe doğru model, doğru efor.](assets/studio/orkestra-tr.svg)](https://github.com/yigityildiz0/orkestra#turkce)<br>**[Orkestra](https://github.com/yigityildiz0/orkestra#turkce)** |
| [![Claude Usage Band — Limit, tahmin ve bağlam istem kutusunda.](assets/studio/claude-usage-band-tr.svg)](https://github.com/yigityildiz0/claude-usage-band#turkce)<br>**[Claude Usage Band](https://github.com/yigityildiz0/claude-usage-band#turkce)** | [![Claude Pixel Office — Ajanlarını masalarında çalışırken izle.](assets/studio/claude-pixel-office-tr.svg)](https://github.com/yigityildiz0/claude-pixel-office#turkce)<br>**[Claude Pixel Office](https://github.com/yigityildiz0/claude-pixel-office#turkce)** |
| [![Yörünge — Sohbetin arkasında güneş, halka ve yengeç.](assets/studio/yorunge-tema-tr.svg)](https://github.com/yigityildiz0/yorunge-tema#turkce)<br>**[Yörünge](https://github.com/yigityildiz0/yorunge-tema#turkce)** | [![Türkçe Usta — Doğal ve TDK kurallarına uygun Türkçe.](assets/studio/turkce-usta-tr.svg)](https://github.com/yigityildiz0/turkce-usta)<br>**[Türkçe Usta](https://github.com/yigityildiz0/turkce-usta)** |
| [![BetterDiscord Launcher — Tanıdan onarıma daha açık bir yol.](assets/studio/betterdiscord-auto-repair-launcher-tr.svg)](https://github.com/yigityildiz0/betterdiscord-auto-repair-launcher#turkce)<br>**[BetterDiscord Launcher](https://github.com/yigityildiz0/betterdiscord-auto-repair-launcher#turkce)** |  |

Ayrıca: [iamyigit-site](https://github.com/yigityildiz0/iamyigit-site/blob/main/README.tr.md), iki dilli (Türkçe ve İngilizce) Next.js kişisel site başlangıç projesi; açık/koyu tema ve testlerle.

## Birlikte nasıl çalışır

Her proje tek başına çalışır. Kadran’ı da kurarsan diğerleri ondan canlı veri alır: kota bandı ve Orkestra kalan limitleri okur, Pixel Office başka terminallerde çalışan ajanları da masaya oturtur.

```mermaid
flowchart LR
  B["Kadran<br/>yerel kota servisi"] -->|"kalan limitler"| U["Claude Usage Band"]
  B -->|"dış ajanlar"| P["Claude Pixel Office"]
  B -->|"canlı kota"| O["Orkestra"]
  O -->|"işi dağıtır"| M["Claude · Codex · Antigravity"]
  U <-->|"tek oto-sıkıştırma ayarı"| P
  T["Türkçe Usta"] -.->|"her ajanda çalışır"| M
```

## Kurulum

| Proje | Nerede çalışır | Kurulum |
|---|---|---|
| **Kadran** | Windows 10/11 | Kurulum dosyasını [Releases](https://github.com/yigityildiz0/kadran/releases/latest) sayfasından indir |
| **Orkestra** | Claude Code (+ Codex, Antigravity) | `~/.claude/skills/orkestra` klasörüne klonla, sonra `ork.py kur` çalıştır ([adımlar](https://github.com/yigityildiz0/orkestra#turkce#kurulum)) |
| **Claude Usage Band** | Claude Code | `/plugin install kota-bandi --marketplace yigityildiz0/claude-usage-band` |
| **Claude Pixel Office** | Claude Code | `/plugin install piksel-ofis --marketplace yigityildiz0/claude-pixel-office` |
| **Yörünge** | Claude masaüstü uygulaması (Code sekmesi) | `claude plugin install yorunge-tema --marketplace yigityildiz0/yorunge-tema` |
| **Türkçe Usta** | Claude Code, Codex, Gemini CLI | [turkce-usta.zip](https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip) dosyasını indir |
| **BetterDiscord Launcher** | Windows 10/11 | [Releases](https://github.com/yigityildiz0/betterdiscord-auto-repair-launcher/releases/latest) sayfasından indir |

<details>
<summary><strong>Kurulumu yapay zekâna mı bırakmak istersin?</strong></summary>

Bunu Claude Code, Codex ya da Antigravity’ye yapıştır, proje adını değiştir:

```text
https://github.com/yigityildiz0/<proje> projesini bilgisayarıma kur. Önce README ve AGENTS.md dosyalarını oku, sistemime uygun adımları izle, sonra belgede yazan kontrolleri çalıştırıp sonucu bana söyle.
```

</details>

---

Ücretsiz ve açık kaynak; her repo kendi lisansını belirtir. Anthropic, OpenAI ya da Google ile bağlantısı yoktur.

[Web sitem](https://iamyigit.com) · [Tüm repolar](https://github.com/yigityildiz0?tab=repositories) · [Profil kaynağı](https://github.com/yigityildiz0/yigityildiz0)
