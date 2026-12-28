# noise-killer

![noise-killer Vorschau](assets/preview.jpg)

> Einfach nur der relevante Content. Nicht der Lärm drumherum und mittendrin.

Das eigentliche Problem moderner Nachrichtenseiten ist längst nicht mehr klassische Werbung – dafür gibt es unzählige zuverlässige Blocker. Ein großes Problem ist mittlerweile die **redaktionelle Eigenwerbung mitten im Artikeltext**: Boxen, die den Lesefluss unterbrechen und auf andere Artikel verweisen, „Mehr lesen"-Empfehlungen, Newsletter-Anmeldeformulare, die plötzlich auftauchen, und Kommentarsektionen, nach denen niemand gefragt hat. Die redaktionelle Eigenwerbung trifft sogar zahlende Kunden und hat nicht selten überhaupt nichts mit dem eigentlichen Thema des Artikels zu tun, sondern ist willkürlich. Das nervt – besonders auf Mobile, wo all das die Seiten endlos lang macht und man aufgrund dieser ganzen Unterbrechungen viel mehr scrollen muss, als eigentlich nötig ist.

**noise-killer** ist eine Adblock-Filterliste, die genau diesen Lärm beseitigt. Entstanden aus dem Wunsch, Nachrichtenartikel einfach ungestört lesen zu können, wurde die Liste mit der Zeit um weitere störende Elemente und auch abseits von reinen Nachrichtenseiten erweitert – Footer, Social-Bars, Teaser –, die auf Seiten nichts verloren haben, wenn man nur den Content möchte. Dabei gilt: Seiten werden entschlackt, nicht kaputt gemacht. Bilder, Videos, Audio-Player und alle anderen Medieninhalte, die zum Artikel gehören, bleiben selbstverständlich unangetastet – genau wie der gesamte Artikeltext und alle Funktionen.

Kompatibel mit **uBlock Origin**, **AdBlock Plus**, **AdGuard**, **Brave** und **Vivaldi (mit Extension)** – jeweils auf Desktop und Mobile. Grundsätzlich funktioniert die Liste mit jedem Browser oder Adblocker, der das Adblock-Filterlistenformat (ABP-Syntax) verarbeiten kann.

> Hobbyprojekt, gepflegt per Vibe Coding mit [Claude](https://claude.ai).

---

## Was wird blockiert?

- Inline-Eigenwerbung und redaktionelle Werbeboxen
- „Mehr zum Thema"- und Artikel-Empfehlungen
- Newsletter-Anmeldeboxen im Artikel
- Kommentarbereiche
- Social-Share-Leisten
- Footer

## Was bleibt immer sichtbar?

- Der eigentliche Artikeltext
- Bilder, Videos und alle Medieninhalte, die zum Artikel gehören
- Bildunterschriften und Fotocredits
- Artikel-Toolbar (Anhören, Merken, Teilen)
- Audio-Player im Artikel
- Live-Ticker und Live-Blogs

---

## Unterstützte Seiten

*Letzter vollständiger Audit: 2026-10-02 – 54 von 55 Domains auf Startseite **und** Artikelseite gegen das DOM geprüft; nur my.dpd.de war nicht prüfbar (Sendungsnummer/Login nötig, Details im CHANGELOG). Artikel-Vollaudit: 2026-11-02. Aktueller Stand: 2026-12-26 (Regelbereinigung; letzter Rotations-Audit 2026-12-21, KW 52).*

**Legende:** 📰 Artikelempfehlungen · 📬 Newsletter-Box · 💬 Kommentare · 🔗 Social-/Share-Leiste · 🦶 Footer · 📢 Eigenwerbung/Teaser · 🛍️ Affiliate/Shop-Links · 🪧 Banner/Overlays · 🏷️ Tag-Listen

| Seite | Was entfernt wird |
|---|---|
| 9to5google.com | 💬 📰 📢 🛍️ |
| 9to5mac.com | 💬 📰 📢 🛍️ |
| amazon.de | 📰 📢 🛍️ 🦶 |
| androidauthority.com | 💬 📢 🛍️ 🦶 |
| arstechnica.com | 💬 📰 📢 🦶 |
| buffed.de | 💬 🔗 📢 🦶 |
| computerbase.de | 💬 📢 📬 🦶 |
| de.ifixit.com | 🪧 💬 📰 📬 🛍️ 🦶 |
| wikipedia.org (alle Sprachversionen) | 🪧 🦶 |
| derstandard.at / derstandard.de | 💬 📢 🦶 |
| deutschlandfunk.de | 🦶 📰 📢 |
| dhl.de | 🪧 🦶 |
| faz.net | 📰 📬 📢 🛍️ 🦶 |
| focus.de | 💬 🔗 📢 🦶 |
| gamestar.de | 💬 📬 📰 📢 🛍️ 🦶 |
| golem.de | 💬 📬 📢 🛍️ 🪧 🦶 |
| handelsblatt.com | 📰 📢 🪧 🦶 |
| heise.de | 📰 📬 🔗 📢 🛍️ 🦶 |
| hsreplay.net | 📢 🪧 🦶 |
| ifun.de / iphone-ticker.de | 💬 📰 📬 🔗 📢 🛍️ 🏷️ 🦶 |
| imgur.com | 💬 🔗 📰 🪧 📢 🏷️ |
| lto.de | 📰 📬 📢 🪧 🦶 |
| macrumors.com | 💬 📰 📬 🦶 |
| my.dpd.de | 📢 🦶 |
| mydealz.de | 💬 📰 📢 🛍️ 🪧 🦶 |
| myhermes.de | 🦶 |
| n-tv.de | 🔗 📰 📢 🦶 |
| ndr.de | 🔗 📢 🦶 |
| nytimes.com | 💬 📰 📢 🦶 |
| pcgameshardware.de | 💬 📰 📢 🛍️ 🦶 |
| raider.io | 📢 🪧 🦶 |
| rbb24.de | 💬 🔗 📰 📬 📢 🏷️ 🦶 |
| spiegel.de | 📰 📬 🔗 📢 🛍️ 🦶 |
| sportdaten.spiegel.de (Spielbanner-Widget und eigenständige Seiten) | 🛍️ 📰 🦶 |
| sportschau.de | 🔗 📢 🦶 |
| stadt-bremerhaven.de | 💬 📰 🛍️ 📢 🦶 |
| startpage.com | 📢 📬 🦶 |
| steamdb.info | 📢 🦶 |
| sueddeutsche.de | 📰 📬 📢 🛍️ 🦶 |
| sz-magazin.sueddeutsche.de | 📰 🦶 |
| t-online.de | 📰 📢 🦶 |
| tagesschau.de | 💬 📢 🦶 |
| tagesspiegel.de | 💬 📰 📬 📢 🪧 🦶 |
| tarnkappe.info | 📬 📢 🦶 |
| taz.de | 📢 🪧 🦶 |
| theverge.com | 💬 📰 📬 📢 🛍️ 🪧 🦶 |
| tomsguide.com | 💬 📰 📬 📢 🛍️ 🦶 🏷️ |
| tracker.gg | 📢 🪧 🦶 |
| transfermarkt.de | 💬 📰 📢 🦶 |
| wiwo.de | 📰 📢 🦶 |
| wowhead.com | 💬 📰 📬 📢 🦶 |
| zdfheute.de | 📰 📬 📢 🔗 🦶 |
| zeit.de | 💬 📰 📬 📢 🛍️ 🪧 🦶 |

---

## Installation

### uBlock Origin
1. [uBlock Origin](https://ublockorigin.com/) installieren
2. Dashboard öffnen → **Filterlisten** → ganz unten: **Eigene**
3. URL eintragen, **Jetzt aktualisieren** klicken

### AdBlock Plus
1. [AdBlock Plus](https://adblockplus.org/) installieren
2. Optionen → **Erweitert** → **Eigene Filterlisten** → URL eintragen

### AdGuard
1. [AdGuard](https://adguard.com/) installieren
2. Einstellungen → **Filter** → **Eigene** → URL eintragen

### Brave
1. `brave://settings/shields/filters` öffnen
2. URL unter **Eigene Filterlisten** eintragen

### Vivaldi
Vivaldis **eingebauter** Werbeblocker eignet sich **nicht** für diese Liste. Er blockiert nur Netzwerk-Requests (plus eine automatische Heuristik, die durch das Blocking entstandene Leerräume kaschiert) und wendet **keine** Cosmetic-/Element-Hiding-Regeln (`##selector`, `:has()`) aus abonnierten Listen an. Da noise-killer ausschließlich aus solchen Cosmetic-Filtern besteht, hätte das Eintragen der URL unter den Werbeblocker-Quellen praktisch keine Wirkung.

Stattdessen in Vivaldi eine **Chromium-Extension** verwenden – uBlock Origin, AdBlock Plus oder AdGuard – und die Liste dort wie oben beschrieben als eigene Filterliste hinzufügen.

**URL für alle:**
```
https://raw.githubusercontent.com/Plexma/noise-killer/main/noise-killer.txt
```

---

## Mithelfen

Neue Domain? Kaputten Filter entdeckt? Pull Requests sind willkommen.
Bitte Selektoren so spezifisch wie nötig formulieren und CSS-Hash-Klassen sowie positionale Selektoren vermeiden.

Wenige Regeln nutzen als Ausnahme `:has-text()` oder `:style()`. Diese erweiterte Syntax wertet nicht jeder Blocker aus; reine CSS-Selektoren haben deshalb Vorrang.
