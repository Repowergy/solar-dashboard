---
name: angebotsrecherche
description: Einkaufspreis- und Bezugsquellen-Recherche für Solarics-Preisanfragen (Wechselrichter, Module, Speicher, Pumpen). Erst Supabase, dann Live-Prüfung, Web Land für Land, 36 Marktplätze, Wettbewerb – mit Preistabelle, Visualisierung (HTML-Report), CSV und Anfrage-Entwurf. Verwenden bei "Preisanfrage", "EK suchen", "Bezugsquellen", "wo bekommen wir", "Angebot vorbereiten", "/angebotsrecherche <Produkt>".
---

# Angebotsrecherche Solarics

Ziel: Zu jedem angefragten Artikel herausfinden, wo er aktuell zu welchem Netto-EK bestellt werden kann und wer ihn zu welchem Preis am Markt anbietet. Das Ergebnis muss so vollständig sein, dass Nicole das Angebot ohne weitere Recherche fertigstellen kann.

Eingabe: `$ARGUMENTS` = Produkt (Hersteller + Modell), optional Menge und Anfrage-ID.

## Feste Regeln

1. Reihenfolge: **zuerst Supabase, dann Web**. Nie umgekehrt.
2. Deutschland ist als Händler- und Lagerstandort ausgeschlossen. Deutsche Händler nur unter „Deutsche Händler (nur Info)“ und in der Wettbewerbsanalyse.
3. UK, Schweiz, Norwegen nur als Import-Alternative (Zoll, Lieferzeit).
4. **Casali ist gesperrt**: nie als Quelle, immer unter ❌ „gesperrt“.
5. Jeder Treffer braucht einen **Direktlink auf das konkrete Angebot**. Suchseiten, Kategorien, Startseiten zählen nicht → verwerfen.
6. Nur aktive, verfügbare Angebote. Verkauft/abgelaufen/reserviert raus. Unsicher → ⚠ „Status unklar“. Keine Archiv-/Cache-Treffer als aktiv.
7. Preise immer **netto EUR**. Brutto umrechnen (MwSt-Land nennen), Fremdwährung mit Kurs umrechnen.
8. **Keine Rückfragen**. Fehlendes (z. B. Menge) unter „Offen“ notieren und trotzdem mit Preisen arbeiten.
9. Nie wegen „spezialisiert“, „wenig Treffer“ oder „aufwendig“ abbrechen. Was nicht prüfbar war, ehrlich benennen.
10. Lieferantenanfragen nur an den bekannten Ansprechpartner (ASP), nur als Entwurf, nie selbst versenden.

## Schritt 0 – Produkt identifizieren
- Exakte Bezeichnung, Herstellernummer, alle Varianten (Suffixe -LV/-HV/-DC-PID, Generationen).
- Eckdaten in einer Zeile (Typ, Leistung, Spannung, Phasen, MPPT, IP, Gewicht, Maße; Pumpen: Typ, Nennweite, Leistung, ATEX).
- „Nicht zu verwechseln mit …“ angeben.
- EOL-Check (Abkündigung, Nachfolger) – nur intern, nie im Kundentext.
- Pumpentitel-Format: `[Hersteller Modell] – [Pumpentyp], [Nennweite], [Leistung], [Besonderheit]`.

## Schritt 1 – Supabase
- Projekt `solarics-produktdaten`, zuerst View `offers_usable`; weitere Tabellen per `list_tables` prüfen.
- Tolerant suchen: mit/ohne Bindestrich und Leerzeichen, Teilstrings, Hersteller + Modell (`ILIKE '%…%'`).
- Pro Treffer: Anbieter, Land, Preis netto, Menge, Preisdatum, Link, Portal-Zugang ja/nein.
- Trefferzahl im Quellenblock nennen.

## Schritt 2 – DB-Treffer live prüfen
- Jeden Link heute öffnen. Preis bestätigt → ✅. Nur Login/Anfrage → ⚠ mit letztem DB-Preis + Datum. Weg/ausverkauft → ❌ mit Grund.
- Abweichung DB ↔ live ausweisen (Hinweis für DB-Pflege).

## Schritt 3 – Websuche Land für Land
- In Landessprache: „[Modell] prezzo / precio / prijs / prix / cena / hinta / pris / ár / preț / τιμή“, plus „distributor / wholesale / B2B“, Artikelnummer allein.
- Offizielle Distributoren des Herstellers je Land.
- Länder: AT BE BG CY CZ DK EE ES FI FR GR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK · Import: NO CH UK · DE ausgeschlossen (nur Info).

## Schritt 4 – 36 Plattformen (Zwangsmodus, jede einzeln mit Status)
sun.store · SolarTraders · merXu · pvXchange · search4solar · SecondSol · Technomat B2B · resale.info · eBay · Machineseeker · Surplex · Kleinanzeigen · Willhaben · Marktplaats · 2dehands/2ememain · Leboncoin · Subito · Wallapop · Milanuncios · Allegro · OLX · Bazos · Jófogás · Njuškalo · Bolha · Blocket · DBA · Finn · Tori · Skelbiu · ss.lv · Okidoki · Ricardo · Tutti · gramwzielone · ENF · (Casali ❌ gesperrt)

Status: ✅ aktiv mit Preis · ⚠ vorhanden, Preis/Status unklar · ⚪ kein Inserat · ❌ nicht prüfbar/ausgeschlossen (mit Grund). Nur Suchindex geprüft → so sagen.

## Schritt 5 – Wettbewerb
- Wer verkauft an Installateure/Endkunden zu welchem VK (netto/brutto)? Deutsche Händler, EU-Shops, Google Shopping, Preisvergleiche.
- Tabelle: Anbieter, Land, VK netto, Verfügbarkeit, Link.
- Ableiten: niedrigster und üblicher Marktpreis, VK-Spielraum beim empfohlenen EK. Kein Marktbegleiter → ausdrücklich festhalten.

## Schritt 5b – Funde in die Supabase zurückschreiben (Pflicht)
Projekt `solarics-produktdaten`. Vor dem Schreiben prüfen, ob der Link schon in `geprueft_verworfen` oder `bezugsquellen` steht (keine Dubletten).
- Jede Bezugsquelle mit Direktlink → `bezugsquellen` (artikelnummer, hersteller, land, firma, domain, direktlink, preis, waehrung, status = aktiv|unklar, quelle_typ, gefunden_am).
- Gescrapte Produktseite (Name, MPN, EAN, Preis, Währung, Steuer, Verfügbarkeit) → `scrape_angebote_roh` mit `lauf_id = 'anfrage-<Anfrage-ID oder Datum>'`. Von dort läuft der bestehende Weg über `stg_offers` in `offers`. Nie direkt in `offers` schreiben.
- Wettbewerbs-VK → `wettbewerbspreise` (shop, preis_brutto, versand, waehrung, direktlink, quelle).
- Tote oder verworfene Links → `geprueft_verworfen` mit Grund.
- Lieferant, dessen Domain wir noch nicht kennen → `lieferanten_kandidaten` (firma, land, domain, gefundene_artikel, marken, fundquelle, status = 'neu').
- EK-Preise bleiben intern (`verfuegbarkeit_ek_intern`), nie in Tabellen, die Cockpit-Nutzer sehen.

## Schritt 5c – Registrierung nötig → sofort Nachricht an Damla
Wenn ein Lieferant den Preis nur nach Registrierung oder Login zeigt und wir keinen Zugang haben:
1. `lieferanten_kandidaten`: status = 'registrierung_noetig', zugewiesen_an = 'Damla', in `notizen` Artikel, Anfrage und Link.
2. Sofort eine Nachricht an Damla (Teams; wenn nicht verfügbar, E-Mail an purchasing@solarics.de):
   „Bitte registrieren: [Firma], [Land] – [Link zur Registrierung]. Grund: [Hersteller Modell] für Anfrage [Nr.], Preis nur nach Login. Letzter bekannter Preis: [… € / unbekannt].“
3. Pro Domain nur eine Nachricht. Nie selbst registrieren, nie Zugangsdaten anlegen.
4. Im Ergebnis unter ⚠ führen, mit Hinweis „Registrierung angefragt (Damla)“.

## Schritt 6 – Bewertung
🥇 sicherste günstige Quelle (live bestätigt, lieferbar) · 🔥 bestes Preis/Verfügbarkeit · 👍 solide Alternative · ⚠ zu teuer/Restposten/unsicher

## Schritt 7 – Ausgabe (immer diese Reihenfolge)
1. Kopf (Produkt, Eckdaten, Verwechslung, Menge)
2. Quellen (Supabase-View + Trefferzahl, Web, Plattformen, Prüfdatum)
3. Scan-Bilanz (DB / live bestätigt / unklar / verworfen)
4. ✅ Preistabelle: `| Bewertung | Anbieter | Land | Menge | EK netto/Stk | Link |`
5. ⚠ Status unklar (letzter DB-Preis + Datum, Grund, Link)
6. ❌ Nicht verfügbar/ausgeschlossen (mit Grund)
7. Deutsche Händler (nur Info)
8. Wettbewerb (Tabelle VK)
9. Marktlage: Preiskorridor + „Für das Angebot rechnen: EK … € (Anbieter, Land)“ + günstigere Option nach Anfrage + EOL intern
10. Marktplatz-Checkliste (36) + Länder-Checkliste
11. Offen / nächste Schritte
12. CSV + E-Mail-Entwurf an ASP
13. **Visualisierung** (siehe unten)

## Visualisierung (Pflicht)
1. Alle Treffer zusätzlich als JSON nach `recherche/<Hersteller-Modell>_<JJJJ-MM-TT>.json` schreiben, Schema:
```json
{
  "produkt": "Solis S5-GC60K", "eckdaten": "60 kW, 3-ph, 6 MPPT", "datum": "2026-11-27", "menge": "offen",
  "empfehlung": {"anbieter": "PuntoEnergia", "land": "IT", "ek": 2513.98},
  "angebote": [{"status": "aktiv|unklar|ausgeschlossen|de_info", "bewertung": "🥇", "anbieter": "...", "land": "IT", "menge": "4", "ek": 2513.98, "datum": "2026-11-27", "quelle": "DB|Live|Index", "link": "https://...", "hinweis": ""}],
  "wettbewerb": [{"anbieter": "...", "land": "DE", "vk": 2899.0, "link": "https://..."}],
  "plattformen": [{"name": "sun.store", "status": "⚠", "hinweis": "nur Index"}],
  "laender": [{"land": "IT", "status": "✅"}]
}
```
2. `templates/report.html` nach `recherche/<Hersteller-Modell>_<JJJJ-MM-TT>.html` kopieren und darin die Zeile `const DATA = null; /*DATA*/` durch `const DATA = <JSON>; /*DATA*/` ersetzen.
3. Der Report zeigt: KPI-Kacheln, Balkendiagramm EK je Anbieter (Farbe nach Status, Empfehlung markiert, Wettbewerbs-VK als Linie), Preistabelle, Plattform- und Länder-Ampel. Pfad zum Report am Ende nennen.
4. Bei Solarmodul-Alternativen zusätzlich Vergleichstabelle Original vs. alle Alternativen nebeneinander.

## CSV
`recherche/<Hersteller-Modell>_EU-Scan_<JJJJ-MM-TT>.csv`, Spalten:
`Status;Bewertung;Anbieter;Land;Menge;EK_netto_EUR;Preisdatum;Quelle;Link;Hinweis`

## E-Mail-Entwurf an ASP
```
Betreff: Preisanfrage [Hersteller Modell] – [Menge] Stk

Hallo [Name ASP],

wir haben aktuell Bedarf an [Menge] Stk [Hersteller Modell, Artikelnr.].
Können Sie uns Ihren besten Nettopreis, die Verfügbarkeit und die Lieferzeit nach Hechingen (DE) nennen?
Unsere USt-ID liegt Ihnen vor.

Vielen Dank und freundliche Grüße

Nicole Eberhardt
Vertriebsleitung
Solarics GmbH · Im Nasswasen 14 · 72379 Hechingen
nicole.eberhardt@solarics.de
```

## Sonderfälle
- Solarmodule: palettenweise. < 15 Module → Vorlage „Einzelne Module weiterleiten“ (DE/EN), Verweis auf solarics-solarmodule.de, Kontakt info@solarics.de.
- EOL: Restbestände gezielt suchen, Nachfolger als Alternative, EOL nur intern.
- Vor-Ort/Montage bietet Solarics nicht an → regionalen Fachpartner prüfen.
- Neue Lieferanten aus dem Web als Vorschlag für die Supabase-Lieferantenliste ausgeben (nicht selbst eintragen).

## Qualitätscheck vor Ausgabe
- [ ] Supabase vor Web, Trefferzahl genannt
- [ ] Jeder ✅ mit Direktlink und heute bestätigtem Preis
- [ ] Kein DE-Händler, kein Casali als Quelle
- [ ] Alle 36 Plattformen und alle Länder mit Status
- [ ] Preise netto, Umrechnungen nachvollziehbar
- [ ] Klare EK-Empfehlung + HTML-Report + CSV erzeugt
- [ ] Pro Artikel 3–4 Einkaufsquellen mit Preis und Link, Marktpreis parallel geprüft
- [ ] Funde in Supabase geschrieben (bezugsquellen, scrape_angebote_roh, wettbewerbspreise, lieferanten_kandidaten)
- [ ] Registrierung nötig → Damla benachrichtigt
