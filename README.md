# KPD: Eine alternative Geschichte

*Made by McLol*  
*Fork von „Social Democracy: An Alternate History“ – made by Autumn Chen*  
**Spenden / Unterstützen:** [Ko-fi.com/mclol](https://ko-fi.com/mclol)

Ein historisches Strategiespiel auf Basis von **DendryNexus**, gespielt aus der Perspektive der **Kommunistischen Partei Deutschlands (KPD)** ab Januar 1928. Ziel ist es, den Aufstieg des Faschismus zu stoppen und die kapitalistische Ordnung durch Betriebszellen, den Rotfrontkämpferbund (RFB), Massenstreiks oder eine proletarische Einheitsfront zu überwinden.

---

## Features & Inhalte

- **4 Schwierigkeitsgrade + Eigene Einstellungen:** Leicht, Normal, Schwer, Historischer Modus und freie Anpassung.
- **Zweisprachig (DE / EN):** Sofortige Umschaltung zwischen Deutsch (`game.json`) und Englisch (`game-en.json`) oben in der Leiste.
- **KPD-Führung & Berater (10):** Ernst Thälmann, Arthur Ewert, Clara Zetkin, Heinrich Brandler, Wilhelm Pieck, Willi Münzenberg, Heinz Neumann, Walter Ulbricht, Ruth Fischer, Carl von Ossietzky (+ Kabinett bei Regierungsbeteiligung).
- **Aktionskarten:** 20 Parteiarbeits-Karten (`Die Rote Fahne`) und 12 Parlaments- & Massenarbeit-Karten.
- **Historische Events (42):** Wittorf-Affäre, Panzerkreuzer A, Blutmai 1929, Weltwirtschaftskrise, Brüning-Notverordnungen, BVG-Streik, Preußenschlag u. v. m. bis hin zu **7 Endings** (Einheitsfront-Regierung mit Planwirtschaft, Generalstreik, Deutsche Räterepublik u. a.).
- **Integrierter Musikplayer:** Historische Arbeiterlieder der Weimarer Zeit mit Track-Auswahl, Play/Pause, Vor-/Zurückspulen (±10 s), Zeitleiste und Lautstärkeregler.

---

## Projektstruktur

- `source/info.dry` – Spieltitel, Autor und Metadaten
- `source/qdisplays/` – Anzeigetexte für Statusbalken (Komintern, Streikbereitschaft, RGO/ADGB, Fraktionen, Monate)
- `source/scenes/root.scene.dry` – Startvariablen, Fraktionen und Schwierigkeitsgrade
- `source/scenes/post_event.scene.dry` – Monatliche Berechnungen, Wahltrends und KPD-Balancing
- `source/scenes/advisors/` – Berater-Szenen
- `source/scenes/party_affairs/` – Parteiarbeits-Karten (`#kpd_party_affairs`)
- `source/scenes/government_affairs/` – Parlaments- & Regierungskarten (`#kpd_govt_affairs`)
- `source/scenes/events/` – Ereignisse (`#kpd_event`)
- `source/scenes/game_over.scene.dry` – Endings (`#kpd_endings`) und Erfolge
- `scripts/build_en.py` – Erzeugt `out/html/game-en.json` aus `out/html/game.json` und prüft die Szenenstruktur
- `out/html/` – Spielfertige Web-Ausgabe (`index.html`, `game.css`, `game.js`, `img/`, `music/kpd/`, `game.json`, `game-en.json`)

---

## Lokal bauen & starten

1. Abhängigkeiten installieren (einmalig):
   ```powershell
   npm install
   ```
2. Spiel für Deutsch **und** Englisch sauber neu bauen:
   ```powershell
   Remove-Item out\game.json -ErrorAction SilentlyContinue; npx dendrynexus make-html && Copy-Item out\game.json out\html\game.json -Force && python scripts/build_en.py
   ```
3. Lokalen Webserver starten und im Browser `http://localhost:8080` öffnen:
   ```powershell
   python -m http.server 8080 --directory out/html
   ```

---

## Verwendete Bibliotheken

- [DendryNexus](https://github.com/aucchen/dendrynexus)
- [jQuery v1.11.1](https://releases.jquery.com/)
- [d3.js v7](https://d3js.org)
- [d3-parliament](https://github.com/geoffreybr/d3-parliament)
