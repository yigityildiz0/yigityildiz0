<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/studio/hero-tr-dark.svg">
  <img src="assets/studio/hero-tr-light.svg" width="1280" alt="Yiğit Yıldız — yapay zekâ araçları, araştırma ve işe yarayan yazılım">
</picture>

[English](README.md) · **Türkçe**

### Fikirleri işe yarayan şeylere dönüştürmek.

Birden çok yapay zekâ modeliyle aynı anda çalışmak için açık araçlar yapıyorum: limitlerinden ne kaldığını gör, her işi doğru modele gönder, ajanlarını çalışırken izle, Türkçeyi düzgün yazdır. Buradaki her şey ücretsiz ve açık kaynak.

<p>
<img src="https://img.shields.io/badge/lisans-MIT%20%C2%B7%20Apache--2.0-3c873a" alt="Lisans: MIT (Kadran: MIT ya da Apache-2.0)">
<img src="https://img.shields.io/badge/%C3%A7al%C4%B1%C5%9F%C4%B1r-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20Antigravity-d97757" alt="Claude Code, Codex ve Antigravity ile çalışır">
<img src="https://img.shields.io/badge/uygulamalar-Windows%2010%20%7C%2011-1c66b4" alt="Masaüstü uygulamaları: Windows 10 ve 11">
<img src="https://img.shields.io/badge/belgeler-TR%20%7C%20EN-555" alt="Türkçe ve İngilizce belgeler">
</p>

<p>
<a href="#projeler"><img src="assets/studio/button-projects-tr.svg" width="115" height="48" alt="Projeler"></a>
<a href="#kurulum"><img src="assets/studio/button-install-tr.svg" width="118" height="48" alt="Kurulum"></a>
<a href="https://iamyigit.com"><img src="assets/studio/button-website-tr.svg" width="136" height="48" alt="Web sitem"></a>
</p>

## Projeler

Her kart projeyi ve rehberini açar.

| | |
|---|---|
| [![Kadran — Tüm YZ limitlerin tek kadranda.](assets/studio/kadran-tr.svg)](https://github.com/yigityildiz0/kadran/blob/main/README.tr.md)<br>**[Kadran](https://github.com/yigityildiz0/kadran/blob/main/README.tr.md)** · [web sitesi](https://yigityildiz0.github.io/kadran/) | [![Orkestra — Her işe doğru model, doğru efor.](assets/studio/orkestra-tr.svg)](https://github.com/yigityildiz0/orkestra/blob/main/README.tr.md)<br>**[Orkestra](https://github.com/yigityildiz0/orkestra/blob/main/README.tr.md)** |
| [![Claude Usage Band — Limit, tahmin ve bağlam istem kutusunda.](assets/studio/claude-usage-band-tr.svg)](https://github.com/yigityildiz0/claude-usage-band/blob/main/README.tr.md)<br>**[Claude Usage Band](https://github.com/yigityildiz0/claude-usage-band/blob/main/README.tr.md)** | [![Claude Pixel Office — Ajanlarını masalarında çalışırken izle.](assets/studio/claude-pixel-office-tr.svg)](https://github.com/yigityildiz0/claude-pixel-office/blob/main/README.tr.md)<br>**[Claude Pixel Office](https://github.com/yigityildiz0/claude-pixel-office/blob/main/README.tr.md)** |
| [![Yörünge — Sohbetin arkasında güneş, halka ve yengeç.](assets/studio/yorunge-tema-tr.svg)](https://github.com/yigityildiz0/yorunge-tema/blob/main/README.tr.md)<br>**[Yörünge](https://github.com/yigityildiz0/yorunge-tema/blob/main/README.tr.md)** | [![Türkçe Usta — Doğal ve TDK kurallarına uygun Türkçe.](assets/studio/turkce-usta-tr.svg)](https://github.com/yigityildiz0/turkce-usta/blob/main/README.tr.md)<br>**[Türkçe Usta](https://github.com/yigityildiz0/turkce-usta/blob/main/README.tr.md)** |
| [![BetterDiscord Launcher — Tanıdan onarıma daha açık bir yol.](assets/studio/betterdiscord-auto-repair-launcher-tr.svg)](https://github.com/yigityildiz0/betterdiscord-auto-repair-launcher/blob/main/README.tr.md)<br>**[BetterDiscord Launcher](https://github.com/yigityildiz0/betterdiscord-auto-repair-launcher/blob/main/README.tr.md)** |  |

## Birlikte nasıl çalışır

Her proje tek başına çalışır. Kadran’ı da kurarsan diğerleri ondan canlı veri alır: kota bandı ve Orkestra kalan limitleri okur, Pixel Office başka terminallerde çalışan ajanları da masaya oturtur. Kota bandıyla Pixel Office tek bir otomatik sıkıştırma ayarını paylaşır; böylece her sohbetin tek eşiği ve tek yürütücüsü olur.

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

İndirme bağlantıları her zaman en son sürüme gider. Sürüm rozeti projenin sürümler sayfasını ve sürüm notlarını açar.

| Proje | Son sürüm | Nerede çalışır | İndir |
|---|---|---|---|
| **Kadran** | [![Kadran sürümü](https://img.shields.io/github/v/release/yigityildiz0/kadran?label=)](https://github.com/yigityildiz0/kadran/releases/latest) | Windows 10/11 (x64, ARM64, x86) | [![Kadran x64 kurulumunu indir](https://img.shields.io/badge/%C4%B0ND%C4%B0R-x64%20kurulum-1c66b4?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/yigityildiz0/kadran/releases/latest/download/Kadran-x64-setup.exe) [![Kadran web sitesi](https://img.shields.io/badge/WEB%20S%C4%B0TES%C4%B0-Kadran-1c66b4?style=for-the-badge)](https://yigityildiz0.github.io/kadran/)<br>ARM64, x86 ve taşınabilir sürümler: [tüm dosyalar](https://github.com/yigityildiz0/kadran/releases/latest) |
| **Orkestra** | [![Orkestra sürümü](https://img.shields.io/github/v/release/yigityildiz0/orkestra?label=)](https://github.com/yigityildiz0/orkestra/releases/latest) | Claude Code (+ Codex, Antigravity), Python 3.10+ | [![orkestra.zip indir](https://img.shields.io/badge/%C4%B0ND%C4%B0R-orkestra.zip-6f42c1?style=for-the-badge)](https://github.com/yigityildiz0/orkestra/releases/latest/download/orkestra.zip)<br>Ya da klonla, sonra `ork.py kur` çalıştır ([adımlar](https://github.com/yigityildiz0/orkestra/blob/main/README.tr.md#kurulum)) |
| **Claude Usage Band** | [![Kota bandı sürümü](https://img.shields.io/github/v/release/yigityildiz0/claude-usage-band?label=)](https://github.com/yigityildiz0/claude-usage-band/releases/latest) | Claude Code | [![claude-usage-band.zip indir](https://img.shields.io/badge/%C4%B0ND%C4%B0R-claude--usage--band.zip-d97757?style=for-the-badge)](https://github.com/yigityildiz0/claude-usage-band/releases/latest/download/claude-usage-band.zip)<br>`/plugin install kota-bandi --marketplace yigityildiz0/claude-usage-band` |
| **Claude Pixel Office** | [![Pixel Office sürümü](https://img.shields.io/github/v/release/yigityildiz0/claude-pixel-office?label=)](https://github.com/yigityildiz0/claude-pixel-office/releases/latest) | Claude Code | [![claude-pixel-office.zip indir](https://img.shields.io/badge/%C4%B0ND%C4%B0R-claude--pixel--office.zip-d97757?style=for-the-badge)](https://github.com/yigityildiz0/claude-pixel-office/releases/latest/download/claude-pixel-office.zip)<br>`/plugin install piksel-ofis --marketplace yigityildiz0/claude-pixel-office` |
| **Yörünge** | [![Yörünge eklenti sürümü](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fyigityildiz0%2Fyorunge-tema%2Fmain%2F.claude-plugin%2Fmarketplace.json&query=%24.plugins%5B0%5D.version&prefix=v&label=)](https://github.com/yigityildiz0/yorunge-tema/blob/main/README.tr.md) | Claude masaüstü uygulaması (Code sekmesi) | [![Yörünge kurulum rehberi](https://img.shields.io/badge/KURULUM-REHBER%C4%B0-e3a008?style=for-the-badge)](https://github.com/yigityildiz0/yorunge-tema/blob/main/README.tr.md)<br>`claude plugin install yorunge-tema --marketplace yigityildiz0/yorunge-tema` |
| **Türkçe Usta** | [![Türkçe Usta sürümü](https://img.shields.io/github/v/release/yigityildiz0/turkce-usta?label=)](https://github.com/yigityildiz0/turkce-usta/releases/latest) | Claude Code, Codex, Gemini CLI | [![turkce-usta.zip indir](https://img.shields.io/badge/%C4%B0ND%C4%B0R-turkce--usta.zip-9A3B26?style=for-the-badge)](https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip) |
| **BetterDiscord Launcher** | [![BetterDiscord Launcher sürümü](https://img.shields.io/github/v/release/yigityildiz0/betterdiscord-auto-repair-launcher?label=)](https://github.com/yigityildiz0/betterdiscord-auto-repair-launcher/releases/latest) | Windows 10/11 | [![BetterDiscord Launcher son sürümünü indir](https://img.shields.io/badge/%C4%B0ND%C4%B0R-son%20s%C3%BCr%C3%BCm-5865f2?style=for-the-badge&logo=windows&logoColor=white)](https://github.com/yigityildiz0/betterdiscord-auto-repair-launcher/releases/latest)<br>ZIP’i çıkar, sonra `Install.cmd` dosyasını çalıştır |

<details>
<summary><strong>Kurulum komutlarını kopyala</strong></summary>

Claude Code içinde:

```text
/plugin install kota-bandi --marketplace yigityildiz0/claude-usage-band
/plugin install piksel-ofis --marketplace yigityildiz0/claude-pixel-office
```

Terminalde (macOS, Linux ya da Git Bash):

```sh
# Claude masaüstü uygulaması için Yörünge teması
claude plugin install yorunge-tema --marketplace yigityildiz0/yorunge-tema

# Orkestra
git clone https://github.com/yigityildiz0/orkestra ~/.claude/skills/orkestra
python3 -I ~/.claude/skills/orkestra/scripts/ork.py kur

# Claude Code için Türkçe Usta
curl -L -o turkce-usta.zip https://github.com/yigityildiz0/turkce-usta/releases/latest/download/turkce-usta.zip
unzip -o turkce-usta.zip -d ~/.claude/skills

# Gemini CLI için Türkçe Usta
gemini skills install https://github.com/yigityildiz0/turkce-usta
```

Windows PowerShell komutları ve diğer seçenekler her projenin README dosyasında.

</details>

<details>
<summary><strong>Kurulumu yapay zekâna mı bırakmak istersin?</strong></summary>

Bunu Claude Code, Codex ya da Antigravity’ye yapıştır, proje adını değiştir:

```text
https://github.com/yigityildiz0/<proje> projesini bilgisayarıma kur. Önce README dosyasını (varsa AGENTS.md dosyasını da) oku, sistemime uygun adımları izle, sonra belgede yazan kontrolleri çalıştırıp sonucu bana söyle.
```

</details>

<details>
<summary><strong>SSS</strong></summary>

- **Hepsini kurmam gerekiyor mu?** Hayır. Her proje tek başına çalışır; Kadran diğerlerine yalnız canlı limit verisi ekler.
- **Ücretli mi?** Hayır. Birlikte çalıştıkları yapay zekâ hizmetlerinin kendi planları vardır.
- **Windows, Kadran ya da BetterDiscord Launcher için uyarı veriyor.** İkisi de henüz kod imzalı değil, bu yüzden SmartScreen uyarı gösterebilir. Çalıştırmadan önce SHA-256 denetiminin nasıl yapılacağı README dosyalarında anlatılıyor.
- **Hangi sistemlerde çalışır?** Kadran ve BetterDiscord Launcher yalnız Windows’ta çalışır. Eklenti ve skill’lerin hangi ortamda denendiği kendi README dosyalarında yazar.

</details>

<details>
<summary><strong>Kaldırma</strong></summary>

```text
/plugin uninstall piksel-ofis
```

```sh
claude plugin uninstall kota-bandi@claude-usage-band
claude plugin uninstall yorunge-tema@yorunge
```

- **Orkestra:** `~/.claude/skills/orkestra` klasörünü ve `~/.claude/commands/orkestra-guncelle.md` dosyasını sil. Kurallarını ve geçmişini de silmek istersen `~/.orkestra` klasörünü kaldır.
- **BetterDiscord Launcher:** çıkardığın klasördeki `Uninstall.cmd` dosyasını çalıştır.
- **Kadran:** [docs/INSTALL.md](https://github.com/yigityildiz0/kadran/blob/main/docs/INSTALL.md) dosyasına bak. **Türkçe Usta:** README dosyasındaki kaldırma adımlarını izle.

</details>

<details>
<summary><strong>Gizlilik</strong></summary>

Her proje neyi okuduğunu, neyi yazdığını ve neyi gönderdiğini bir gizlilik bölümünde ya da `PRIVACY.md` dosyasında anlatır. Orkestra kişisel dosyalarını yalnız `~/.orkestra` klasöründe tutar. Kadran hiçbir gizli bilgiyi okumaz; girmeyi seçtiğin API anahtarları Windows Kimlik Bilgisi Yöneticisi’nde kalır.

</details>

---

Ücretsiz ve açık kaynak; her repo kendi lisansını belirtir. Anthropic, OpenAI ya da Google ile bağlantısı yoktur.

[Web sitem](https://iamyigit.com) · [Tüm repolar](https://github.com/yigityildiz0?tab=repositories) · [Profil kaynağı](https://github.com/yigityildiz0/yigityildiz0)
