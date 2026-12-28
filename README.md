<a id="english"></a>

<picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/map/en-narrow-dark.svg"><source media="(max-width: 600px)" srcset="assets/map/en-narrow-light.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/map/en-dark.svg"><img src="assets/map/en-light.svg" width="1000" alt="Yiğit Yıldız"></picture>

**English** · [Türkçe](#turkce)

I'm a final-year physiotherapy student in Istanbul who also builds software. I use Claude, Codex and Gemini side by side, and most of these tools make that easier: see what is left of each limit, send every task to the right model, watch the agents work. Every repository here is free and open source.

[Projects](#projects) · [How they fit together](#how-they-fit-together) · [Install](#install) · [iamyigit.com](https://iamyigit.com)

## Projects

### Work with several AI models

<p>
<a href="https://github.com/yigityildiz0/kadran"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/kadran-en-dark.svg"><img src="assets/cards/kadran-en-light.svg" width="415" alt="Kadran: Windows tray app that shows how much of your Claude Code, Codex and Antigravity limits is left."></picture></a>
<a href="https://github.com/yigityildiz0/orkestra"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/orkestra-en-dark.svg"><img src="assets/cards/orkestra-en-light.svg" width="415" alt="Orkestra: Sends each task to a model and effort that can do it well without draining your limits."></picture></a>
<a href="https://github.com/yigityildiz0/claude-usage-band"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/claude-usage-band-en-dark.svg"><img src="assets/cards/claude-usage-band-en-light.svg" width="415" alt="Claude Usage Band: Keeps your limits, the run-out forecast and context use above the Claude Code prompt."></picture></a>
<a href="https://github.com/yigityildiz0/claude-pixel-office"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/claude-pixel-office-en-dark.svg"><img src="assets/cards/claude-pixel-office-en-light.svg" width="415" alt="Claude Pixel Office: A Claude Code mod that shows your chat at work as a live pixel-art office, with your agents at their desks."></picture></a>
<a href="https://github.com/yigityildiz0/instagram-kopru"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/instagram-kopru-en-dark.svg"><img src="assets/cards/instagram-kopru-en-light.svg" width="415" alt="Instagram Köprüsü: Lets your AI assistant use your own Instagram: read, download, and send or publish only with your approval."></picture></a>
<a href="https://github.com/yigityildiz0/x-kopru"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/x-kopru-en-dark.svg"><img src="assets/cards/x-kopru-en-light.svg" width="415" alt="X Köprüsü: Lets your AI assistant use your own X account without the paid API; posts only with your approval."></picture></a>
</p>

### See inside your Obsidian vault

<p>
<a href="https://github.com/yigityildiz0/obsidian-mindscape"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/obsidian-mindscape-en-dark.svg"><img src="assets/cards/obsidian-mindscape-en-light.svg" width="415" alt="Mindscape: Turns your Obsidian vault into a 3D brain or galaxy you can fly through."></picture></a>
<a href="https://github.com/yigityildiz0/obsidian-agent-pulse"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/obsidian-agent-pulse-en-dark.svg"><img src="assets/cards/obsidian-agent-pulse-en-light.svg" width="415" alt="Agent Pulse: Shows which AI agent is reading or writing your Obsidian vault, live."></picture></a>
</p>

### Language, looks and Windows

<p>
<a href="https://github.com/yigityildiz0/turkce-usta"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/turkce-usta-en-dark.svg"><img src="assets/cards/turkce-usta-en-light.svg" width="415" alt="Türkçe Usta: Skill that makes AI write natural Turkish that follows TDK spelling rules."></picture></a>
<a href="https://github.com/yigityildiz0/yorunge-tema"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/yorunge-tema-en-dark.svg"><img src="assets/cards/yorunge-tema-en-light.svg" width="415" alt="Yörünge: Claude Code theme: a sun, orbit rings and tiny crabs behind the chat."></picture></a>
<a href="https://github.com/yigityildiz0/instagram-paneli"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/instagram-paneli-en-dark.svg"><img src="assets/cards/instagram-paneli-en-light.svg" width="415" alt="Instagram Paneli: Free Chrome side panel for Instagram: downloads, follower checks, analytics and a post planner."></picture></a>
<a href="https://iamyigit.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/web-en-dark.svg"><img src="assets/cards/web-en-light.svg" width="415" alt="iamyigit.com: My website: literature search, a test guide and a gait lab for physiotherapy, plus small games."></picture></a>
</p>

## How they fit together

Every project works on its own. Install Kadran as well and the usage band, Pixel Office and Orkestra get live data from it: remaining limits, and agents running in other terminals. In Obsidian, Mindscape draws the events of Agent Pulse by itself.

```mermaid
flowchart LR
  B["Kadran<br/>local quota service"] -->|"remaining limits"| U["Claude Usage Band"]
  B -->|"outside agents"| P["Claude Pixel Office"]
  B -->|"live quotas"| O["Orkestra"]
  O -->|"routes work to"| M["Claude · Codex · Antigravity"]
  T["Türkçe Usta"] -.->|"works in any agent"| M
  M -.->|"read and write notes"| A["Agent Pulse"]
  A -->|"live pulses"| S["Mindscape"]
```

## Install

| Project | Works with | Install |
|---|---|---|
| **Kadran** | Windows 10/11 | Download the setup file from [Releases](https://github.com/yigityildiz0/kadran/releases/latest) |
| **Orkestra** | Claude Code (+ Codex, Antigravity) | Clone into `~/.claude/skills/orkestra`, then run `ork.py kur` ([steps](https://github.com/yigityildiz0/orkestra#install)) |
| **Claude Usage Band** | Claude Code | `/plugin install kota-bandi --marketplace yigityildiz0/claude-usage-band` |
| **Claude Pixel Office** | Claude Code | `/plugin install piksel-ofis --marketplace yigityildiz0/claude-pixel-office` |
| **Mindscape** | Obsidian 1.8.7+ | Add `yigityildiz0/obsidian-mindscape` in the BRAT plugin ([steps](https://github.com/yigityildiz0/obsidian-mindscape#install)) |
| **Agent Pulse** | Obsidian 1.8.7+ (desktop) | Add `yigityildiz0/obsidian-agent-pulse` in the BRAT plugin, then connect your agents ([steps](https://github.com/yigityildiz0/obsidian-agent-pulse#install)) |
| **Türkçe Usta** | Claude, ChatGPT, Gemini, Codex, Antigravity | Download [turkce-usta.zip](https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip) |
| **Yörünge** | Claude desktop app (Code tab) | `claude plugin install yorunge-tema --marketplace yigityildiz0/yorunge-tema` |
| **Instagram Köprüsü** | Windows · Claude Code, Codex, other MCP clients | Download the zip from [Releases](https://github.com/yigityildiz0/instagram-kopru/releases/latest), then follow [the guide](https://github.com/yigityildiz0/instagram-kopru#readme) |
| **X Köprüsü** | Windows · Claude Code, Codex, other MCP clients | Download the zip from [Releases](https://github.com/yigityildiz0/x-kopru/releases/latest), then follow [the guide](https://github.com/yigityildiz0/x-kopru#readme) |
| **Instagram Paneli** | Chrome, Edge | Download the zip from [Releases](https://github.com/yigityildiz0/instagram-paneli/releases/latest), then follow [the guide](https://github.com/yigityildiz0/instagram-paneli#readme) |

<details>
<summary><strong>Prefer to let your AI install it?</strong></summary>

Paste this into Claude Code, Codex or Antigravity and replace the project name:

```text
Install https://github.com/yigityildiz0/<project> on my computer. Read its README first, and AGENTS.md if it has one. Follow the steps for my system, then run the checks it lists and tell me the result.
```

</details>

---

Each repository states its license. Not affiliated with Anthropic, OpenAI, Google or Obsidian. The map redraws itself: a new repository gets its star within a day.

[Website](https://iamyigit.com) · [All repositories](https://github.com/yigityildiz0?tab=repositories) · [How this page is made](https://github.com/yigityildiz0/yigityildiz0/blob/main/tools/render_profile.py)

---

<a id="turkce"></a>

<picture><source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/map/tr-narrow-dark.svg"><source media="(max-width: 600px)" srcset="assets/map/tr-narrow-light.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/map/tr-dark.svg"><img src="assets/map/tr-light.svg" width="1000" alt="Yiğit Yıldız"></picture>

[English](#english) · **Türkçe**

İstanbul'da fizyoterapi son sınıf öğrencisiyim, bir yandan da yazılım yapıyorum. Claude, Codex ve Gemini'yi yan yana kullanıyorum; buradaki araçların çoğu bunu kolaylaştırıyor: Hangi limitten ne kaldığını gör, her işi doğru modele gönder, ajanlarını çalışırken izle. Buradaki bütün depolar ücretsiz ve açık kaynak.

[Projeler](#projeler) · [Birlikte nasıl çalışır](#birlikte-nasıl-çalışır) · [Kurulum](#kurulum) · [iamyigit.com](https://iamyigit.com)

## Projeler

### Birden çok yapay zekâ modeliyle çalış

<p>
<a href="https://github.com/yigityildiz0/kadran/blob/main/README.tr.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/kadran-tr-dark.svg"><img src="assets/cards/kadran-tr-light.svg" width="415" alt="Kadran: Claude Code, Codex ve Antigravity limitlerinden ne kaldığını sistem tepsisinde gösterir."></picture></a>
<a href="https://github.com/yigityildiz0/orkestra#turkce"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/orkestra-tr-dark.svg"><img src="assets/cards/orkestra-tr-light.svg" width="415" alt="Orkestra: Her işi, limitini tüketmeden iyi yapabilecek modele ve efora gönderir."></picture></a>
<a href="https://github.com/yigityildiz0/claude-usage-band#turkce"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/claude-usage-band-tr-dark.svg"><img src="assets/cards/claude-usage-band-tr-light.svg" width="415" alt="Claude Usage Band: Limitleri, bitiş tahminini ve bağlam kullanımını Claude Code istem kutusunun üstünde tutar."></picture></a>
<a href="https://github.com/yigityildiz0/claude-pixel-office#turkce"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/claude-pixel-office-tr-dark.svg"><img src="assets/cards/claude-pixel-office-tr-light.svg" width="415" alt="Claude Pixel Office: Sohbetindeki çalışmayı canlı bir piksel ofiste gösteren Claude Code modu; ajanların masalarında çalışır."></picture></a>
<a href="https://github.com/yigityildiz0/instagram-kopru"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/instagram-kopru-tr-dark.svg"><img src="assets/cards/instagram-kopru-tr-light.svg" width="415" alt="Instagram Köprüsü: Yapay zekâ asistanının kendi Instagram hesabını kullanmasını sağlar: okur, indirir, yalnız onayınla gönderir."></picture></a>
<a href="https://github.com/yigityildiz0/x-kopru"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/x-kopru-tr-dark.svg"><img src="assets/cards/x-kopru-tr-light.svg" width="415" alt="X Köprüsü: Yapay zekâ asistanının ücretli API olmadan kendi X hesabını kullanmasını sağlar; yalnız onayınla gönderir."></picture></a>
</p>

### Obsidian kasanın içini gör

<p>
<a href="https://github.com/yigityildiz0/obsidian-mindscape#turkce"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/obsidian-mindscape-tr-dark.svg"><img src="assets/cards/obsidian-mindscape-tr-light.svg" width="415" alt="Mindscape: Obsidian kasanı, içinde gezebileceğin üç boyutlu bir beyne ya da galaksiye çevirir."></picture></a>
<a href="https://github.com/yigityildiz0/obsidian-agent-pulse#turkce"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/obsidian-agent-pulse-tr-dark.svg"><img src="assets/cards/obsidian-agent-pulse-tr-light.svg" width="415" alt="Agent Pulse: Hangi yapay zekâ ajanının Obsidian kasanı okuduğunu ya da yazdığını canlı gösterir."></picture></a>
</p>

### Dil, görünüm ve Windows

<p>
<a href="https://github.com/yigityildiz0/turkce-usta"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/turkce-usta-tr-dark.svg"><img src="assets/cards/turkce-usta-tr-light.svg" width="415" alt="Türkçe Usta: Yapay zekâya doğal ve TDK&#x27;ye uygun Türkçe yazdıran beceri."></picture></a>
<a href="https://github.com/yigityildiz0/yorunge-tema#turkce"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/yorunge-tema-tr-dark.svg"><img src="assets/cards/yorunge-tema-tr-light.svg" width="415" alt="Yörünge: Claude Code teması: sohbetin arkasında güneş, yörünge halkaları ve minik yengeçler."></picture></a>
<a href="https://github.com/yigityildiz0/instagram-paneli"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/instagram-paneli-tr-dark.svg"><img src="assets/cards/instagram-paneli-tr-light.svg" width="415" alt="Instagram Paneli: Instagram için ücretsiz Chrome yan paneli: indirme, takip denetimi, analiz ve paylaşım takvimi."></picture></a>
<a href="https://iamyigit.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/web-tr-dark.svg"><img src="assets/cards/web-tr-light.svg" width="415" alt="iamyigit.com: Web sitem: fizyoterapi için literatür arama, test rehberi ve yürüyüş laboratuvarı, bir de küçük oyunlar."></picture></a>
</p>

## Birlikte nasıl çalışır

Her proje tek başına çalışır. Kadran'ı da kurarsan kota bandı, Pixel Office ve Orkestra ondan canlı veri alır: kalan limitler ve başka terminallerde çalışan ajanlar. Obsidian tarafında Mindscape, Agent Pulse'ın olaylarını kendi içinde çizer.

```mermaid
flowchart LR
  B["Kadran<br/>yerel kota servisi"] -->|"kalan limitler"| U["Claude Usage Band"]
  B -->|"dış ajanlar"| P["Claude Pixel Office"]
  B -->|"canlı kota"| O["Orkestra"]
  O -->|"işi dağıtır"| M["Claude · Codex · Antigravity"]
  T["Türkçe Usta"] -.->|"her ajanda çalışır"| M
  M -.->|"notları okur ve yazar"| A["Agent Pulse"]
  A -->|"canlı atımlar"| S["Mindscape"]
```

## Kurulum

| Proje | Nerede çalışır | Kurulum |
|---|---|---|
| **Kadran** | Windows 10/11 | Kurulum dosyasını [Releases](https://github.com/yigityildiz0/kadran/releases/latest) sayfasından indir |
| **Orkestra** | Claude Code (+ Codex, Antigravity) | `~/.claude/skills/orkestra` klasörüne klonla, sonra `ork.py kur` çalıştır ([adımlar](https://github.com/yigityildiz0/orkestra#kurulum)) |
| **Claude Usage Band** | Claude Code | `/plugin install kota-bandi --marketplace yigityildiz0/claude-usage-band` |
| **Claude Pixel Office** | Claude Code | `/plugin install piksel-ofis --marketplace yigityildiz0/claude-pixel-office` |
| **Mindscape** | Obsidian 1.8.7+ | BRAT eklentisine `yigityildiz0/obsidian-mindscape` ekle ([adımlar](https://github.com/yigityildiz0/obsidian-mindscape#kurulum)) |
| **Agent Pulse** | Obsidian 1.8.7+ (masaüstü) | BRAT eklentisine `yigityildiz0/obsidian-agent-pulse` ekle, sonra ajanlarını bağla ([adımlar](https://github.com/yigityildiz0/obsidian-agent-pulse#kurulum)) |
| **Türkçe Usta** | Claude, ChatGPT, Gemini, Codex, Antigravity | [turkce-usta.zip](https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip) dosyasını indir |
| **Yörünge** | Claude masaüstü uygulaması (Code sekmesi) | `claude plugin install yorunge-tema --marketplace yigityildiz0/yorunge-tema` |
| **Instagram Köprüsü** | Windows · Claude Code, Codex ve diğer MCP istemcileri | Zip dosyasını [Releases](https://github.com/yigityildiz0/instagram-kopru/releases/latest) sayfasından indir, [kılavuzu](https://github.com/yigityildiz0/instagram-kopru#readme) izle |
| **X Köprüsü** | Windows · Claude Code, Codex ve diğer MCP istemcileri | Zip dosyasını [Releases](https://github.com/yigityildiz0/x-kopru/releases/latest) sayfasından indir, [kılavuzu](https://github.com/yigityildiz0/x-kopru#readme) izle |
| **Instagram Paneli** | Chrome, Edge | Zip dosyasını [Releases](https://github.com/yigityildiz0/instagram-paneli/releases/latest) sayfasından indir, [kılavuzu](https://github.com/yigityildiz0/instagram-paneli#readme) izle |

<details>
<summary><strong>Kurulumu yapay zekâna mı bırakmak istersin?</strong></summary>

Bunu Claude Code, Codex ya da Antigravity'ye yapıştır, proje adını değiştir:

```text
https://github.com/yigityildiz0/<proje> projesini bilgisayarıma kur. Önce README dosyasını, varsa AGENTS.md dosyasını oku. Sistemime uygun adımları izle, sonra belgede yazan kontrolleri çalıştırıp sonucu bana söyle.
```

</details>

---

Her depo kendi lisansını belirtir. Anthropic, OpenAI, Google ya da Obsidian ile bağlantısı yoktur. Harita kendini yeniler: Yeni depo en geç bir gün içinde yıldızını alır.

[Web sitem](https://iamyigit.com) · [Bütün depolar](https://github.com/yigityildiz0?tab=repositories) · [Bu sayfa nasıl yapılıyor](https://github.com/yigityildiz0/yigityildiz0/blob/main/tools/render_profile.py)
