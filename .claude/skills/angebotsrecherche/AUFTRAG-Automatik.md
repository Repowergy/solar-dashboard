# Entwicklungsauftrag: Recherche startet sofort bei Anfrage-Eingang

Stand 27.11.2026 · Auftraggeberin: Nicole Eberhardt, Solarics GmbH

## Ziel

Sobald eine Anfrage eingeht, läuft ohne Klick diese Kette je Position:

1. Supabase prüfen: wer hat das Produkt, zu welchem Preis, mit welchem Stand.
2. Bekannte Lieferanten live prüfen (mit hinterlegten Zugängen).
3. Live-Suche im Web über zwei KI-Schnittstellen parallel (Anthropic und OpenAI, jeweils mit Websuche).
4. Jede gefundene Angebotsseite direkt scrapen und in die Supabase schreiben.
5. Wo eine Registrierung nötig ist: sofort Nachricht an Damla.
6. Marktpreise (Wettbewerb) erfassen.
7. Ergebnis am Vorgang anzeigen: 3–4 Einkaufsquellen mit EK netto und Direktlink, Marktpreis, Empfehlung, Diagramm.

## Ist-Stand (aus den Datenbanken gelesen am 27.11.2026)

Die Bausteine gibt es schon, sie laufen aber nicht mehr zusammen.

**Projekt `solarics-produktdaten` (eqsahnvyxjavdmrjehsx)**
- `anfrage_jobs`: Job-Queue, je Position ein Job pro Worker (`verfuegbarkeit`, `bezugsquellen`, `wettbewerbspreise`). Worker pollen `status = 'offen'`.
- Ergebnistabellen: `verfuegbarkeit_checks`, `verfuegbarkeit_ek_intern`, `bezugsquellen`, `wettbewerbspreise`, `recherche_berichte`, `geprueft_verworfen`, `lieferanten_kandidaten`, `hersteller_vertrieb`, `wettbewerber` (41 Shops), `wettbewerbspreise_liste`.
- Scrape-Weg: `scrape_angebote_roh` → `stg_offers` → `offers` (3,7 Mio. Zeilen), dazu `scrape_triage`, `scrape_laeufe`.
- Edge Functions: `openclaw-eingang`, `browser-eingang`, `preis-vorschlaege`, `eol-register`, `lovable-product-search`.

**Projekt `offers2027-crm` (inacowblqivmaynmwedo)**
- `cases` (Vorgänge), `mail_messages`, `tasks`, `supplier_offers`, `suppliers` (8.379), `supplier_contacts`, `quotes`, `quote_items`, `ai_calls`.
- Edge Functions u. a. `ai-worker`, `mailbox-sync`, `purchase-draft`, `quote-draft`.

**Was nicht läuft**
1. **Kein Auslöser.** Auf `anfrage_jobs` gibt es keinen Trigger, und kein Cron-Job legt Jobs an. Der letzte reguläre Job wurde am 23.10.2026 angelegt. Im neuen CRM hängt an `cases` kein Trigger, der die Recherche startet. Neue Anfragen lösen also nichts aus.
2. **Worker stehen.** Letzter Abschluss am 07.11.2026. Kein Job mit Status `offen`.
3. **API-Schlüssel.** `bezugsquellen`: 4.247 Jobs mit Fehler, fast alle „Anthropic-API 401: API key is invalid“. `wettbewerbspreise`: 1.528 Fehler, laut Meldung „credit balance is too low“. Im CRM funktioniert der Anthropic-Schlüssel (`ai_calls` heute ok).
4. **Datenbank-Timeout.** `verfuegbarkeit`: 528 Fehler „Quellen-Lookup: statement timeout“.
5. **Nur Anthropic.** Eine zweite Schnittstelle (OpenAI) ist in den Fehlerbildern nirgends zu sehen.
6. **Damla bekommt nichts.** `lieferanten_kandidaten`: 342 Einträge, alle `status = 'neu'`, niemand zugewiesen, letzter Eintrag vom 29.08.2026.
7. Viele Jobs stehen auf `manuell` (rund 11.300) oder `pausiert` (603).

Bitte zuerst im Repo prüfen, wo die Worker laufen (VPS/OpenClaw oder Edge Function) und wo die Positionen eines Vorgangs im CRM liegen. Dann einen kurzen Plan vorlegen und umsetzen.

## Soll

### 1. Auslöser (sofort)
- Neuer Vorgang im CRM (`cases` angelegt, oder Positionen ergänzt) → Edge Function `anfrage-eingang` → legt in `solarics-produktdaten.anfrage_jobs` je Position drei Jobs an (`verfuegbarkeit`, `bezugsquellen`, `wettbewerbspreise`), `status = 'offen'`, hohe `prioritaet`.
- Idempotent: dieselbe Position erzeugt keine zweiten Jobs (eindeutiger Schlüssel auf anfrage_id + position_nr + worker_typ).
- Zielwerte: Jobs spätestens 1 Minute nach Eingang angelegt, DB-Ergebnis nach 2 Minuten sichtbar, Live-Suche nach 10 Minuten fertig.
- Worker dürfen nicht mehr nur per Hand anlaufen: Dauerlauf oder Cron jede Minute, mit Überwachung (Alarm, wenn ein Job länger als 15 Minuten `offen` ist).

### 2. Worker `verfuegbarkeit` (Supabase zuerst)
- Suche über `offers_usable` bzw. `products`/`offers` per normalisierter Herstellernummer und `product_id`, nicht per `ILIKE` über die ganze Tabelle. Timeout beheben (Index oder vorhandene Suche `lovable-product-search` nutzen).
- Ergebnis: wer hat das Produkt, Preis, Menge, Stand. Bekannte Lieferanten mit Zugang live prüfen → `verfuegbarkeit_checks`, EK nur in `verfuegbarkeit_ek_intern`.

### 3. Worker `bezugsquellen` (Live-Suche mit zwei Schnittstellen)
- Anthropic und OpenAI parallel abfragen, beide mit Websuche, mit dem Suchablauf aus `SKILL.md` (Land für Land, Landessprache, 36 Plattformen).
- Ergebnisse zusammenführen, pro Domain entdoppeln, gegen `geprueft_verworfen` prüfen.
- **Keinem Modell-Ergebnis blind trauen:** jede URL wird abgerufen. Nur wenn die Seite das Produkt und einen Preis zeigt, gilt der Treffer als `aktiv`. Preis nur nach Login → `unklar`. Seite tot → `geprueft_verworfen`.
- Schreiben: Treffer → `bezugsquellen`. Gescrapte Seite → `scrape_angebote_roh` mit `lauf_id = 'anfrage-<id>'`, von dort über den bestehenden Weg in `offers`. Unbekannte Domain → `lieferanten_kandidaten`.
- Ziel je Position: 3–4 Einkaufsquellen mit EK netto und Direktlink.

### 4. Registrierung nötig → Damla
- Erkennung: Preis nur nach Login oder Registrierung, und wir haben keinen Zugang.
- `lieferanten_kandidaten`: `status = 'registrierung_noetig'`, `zugewiesen_an = 'Damla'`, Artikel, Vorgang und Link in `notizen`.
- Sofort Nachricht an Damla: Teams, sonst E-Mail an purchasing@solarics.de. Inhalt: Firma, Land, Registrierungslink, Artikel, Vorgangsnummer, letzter bekannter Preis.
- Pro Domain eine Nachricht, nicht bei jeder Anfrage neu. Zusätzlich Aufgabe im CRM (`tasks`) am Vorgang.
- Das System registriert sich nie selbst und legt keine Zugangsdaten an.
- Sobald Damla den Zugang einträgt, wird der Job für diese Domain erneut gestartet.

### 5. Worker `wettbewerbspreise` (Marktpreis)
- Zuerst `wettbewerbspreise_liste` und die feste Liste `wettbewerber`, dann Live-Suche.
- Jeder Fund mit Direktlink → `wettbewerbspreise`. Brutto in netto umrechnen, Land der MwSt beachten.
- Ergebnis: niedrigster und üblicher Marktpreis je Position.

### 6. Anzeige am Vorgang
- Karte je Position wie in `templates/report.html`: Empfehlung „Für das Angebot rechnen“, Balkendiagramm EK je Anbieter (aktiv / unklar / DE nur Info), niedrigster Wettbewerbs-VK als Linie, Tabelle mit Direktlinks, Status der drei Worker.
- Hinweis „Registrierung angefragt (Damla)“ an betroffenen Quellen.
- EK-Preise nur für das deutsche Team sichtbar.

## Feste Regeln
- Deutschland nicht als Bezugsquelle empfehlen, nur als Info anzeigen. UK, CH, NO nur als Import-Alternative.
- Casali ist gesperrt (auch in den Workern filtern).
- Nur aktive Angebote mit Direktlink auf das konkrete Produkt.
- Lieferantenanfragen werden nie automatisch versendet. Sammelanfragen gibt Nicole einmal täglich per Klick frei. Automatisch geht nur die interne Nachricht an Damla raus.
- EOL nur intern kennzeichnen.
- Schlüssel (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`) nur als Secrets, nie im Code oder im Chat. Den ungültigen alten Anthropic-Schlüssel ersetzen.
- Jeder KI-Aufruf wird mit Kosten in `ai_calls` protokolliert (z. B. `purpose = 'sourcing_live'`, `'competitor_prices'`). Kostenobergrenze je Anfrage einbauen.
- Altbestand (Jobs mit `fehler`, `manuell`, `pausiert`) nicht automatisch neu starten. Nur neue Anfragen und offene Vorgänge.

## Abnahme
1. Testvorgang mit „Huawei SUN2000-100KTL-M1, 4 Stk“ anlegen.
2. Innerhalb von 1 Minute stehen drei Jobs in `anfrage_jobs`.
3. Danach gibt es Zeilen in `verfuegbarkeit_checks`, `bezugsquellen` (mindestens 3 mit Direktlink), `scrape_angebote_roh` und `wettbewerbspreise`.
4. Für eine Quelle mit Login-Pflicht steht ein Eintrag in `lieferanten_kandidaten` mit Zuweisung an Damla, und die Nachricht ist angekommen.
5. Die Karte am Vorgang zeigt Empfehlung, Diagramm und Marktpreis.
6. `ai_calls` zeigt die Kosten des Laufs.
