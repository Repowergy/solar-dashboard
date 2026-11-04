# Phase-C-Pilot: Original + Alternativen bis zur Beschaffbarkeit
Stand 04.11.2026, 11:15 · Nur-Bericht-Modus. Es wurde nichts bestellt, nichts versendet und kein EK verändert.

## Kurzfassung
- **5 echte Anfragen** wurden nacheinander geprüft, mit jeweils höchstens 10 Browsern gleichzeitig. Je Anfrage gibt es einen Beschaffungsauftrag mit Unteraufträgen je Kandidat.
- **Ergebnis:** Für keine der 5 Anfragen gibt es heute eine vollständig belegte Beschaffung. **Eine belegte Teilmenge:** Trina, 2 von 4 Stück, bei sun.store.
- **Logins in den letzten Läufen:** 48 von 50 erfolgreich (96 %). Über alle 90 Pilot-Jobs, also mit den Läufen vor den Korrekturen: 80 von 90.
- **Externe Kosten:** 0 €. Es lief keine Websuche über die App, nur die eigenen Logins und Supabase.
- **Laufzeit je Anfrage:** 109–216 s. Je Shop im Schnitt 91 s, höchstens 215 s. Fehler und Neustarts des Browser-Workers: 0.
- **Der Pilot hat 5 echte Fehler aufgedeckt, alle behoben:**
  1. Markenauswahl: Die Abfrage wurde nach 1000 von 22.284 Zeilen abgeschnitten.
  2. Pausierte Zugänge wurden über einen veralteten Merker „Login funktioniert“ ausgewählt.
  3. Supabase zählte auch Serien-Treffer anderer Varianten mit.
  4. sun.store fand „TSM-500 NEG18R.28“ wegen des Leerzeichens nicht. Der Worker auf dem VPS ist aktualisiert, Prüfwert fe4f1c98a9cd71aa.
  5. Belegte Teilmengen von Marktplätzen wurden verworfen.

## Ergebnis je Anfrage

| Kennzahl | #49747 Axitec AC-375M/60V × 36 | M-2026-1769 JA Solar JAM72D30-545/MB × 36 | #49746 Trina TSM-500NEG18R.28 × 4 | M-2026-1768 Deye SUN-5K-G06P3-EU-BM2-P1 × 1 | #49742 Grundfos 96801426 × 1 |
|---|---|---|---|---|---|
| 1. Supabase-Lieferanten (Spuren) | 5 Original, 2+2 AC-3xxMH, 4 DMEGC | 17 (Alternativen inkl. Serien-Treffer, jetzt gefiltert) | 14 | 9 | 16 (größtenteils Fremdtreffer wie PDFs und Kataloge) |
| 2. B2B-Shops live geprüft | 10 (6 über Marke) | 10 (5 über Marke) | 10 (8 über Marke) | 10 (7 über Marke) | 10 (3 über Marke) |
| 3. Logins erfolgreich | 9 | 10 | 9 | 10 | 10 |
| 4. Exakte MPN-Treffer | 0 | 0 | **1** (sun.store) | **1** (sun.store) | 0 |
| 5. Alternativen technisch geprüft | 4: AC-375MH/120V **B**, AC-380MH/120V **B**, Solar-Fabrik S3 **B**, DMEGC **D** (1000 V) | 2: JAM72D30-525/MB, -530/MB, ohne Datenblattvergleich | 0, keine hinterlegt | 0, keine hinterlegt | 0, nur derselbe Artikel im Katalog |
| 6. Eigene Beschaffungssuche je Alternative | 4 von 4 | 2 von 2 | – | – | – |
| 7. Vollständige lieferbare Angebote | 0 | 0 | 0 | 0 | 0 |
| 8. Wirklich verfügbare Menge | 0 | 0 | **2 von 4** | 0 (sun.store erst ab 12 Stk) | 0 |
| 9. Belastbare Netto-EKs | – | – | **60,11 €** (sun.store, Lager Spanien, 1 Tag) | 360 € nur ab 12 Stk, für 1 Stk nicht belastbar | – |
| 10. Was fehlt bis zum versandfertigen Entwurf | Bezugsquelle: Preisanfragen (Entwürfe vorhanden), Solar Energy Point manuell (Captcha) | Bezugsquelle: 17 JA-Marken-Zugänge pausiert, siehe Ace-Liste | 2 weitere Stück: zweite Quelle oder Palettenangebot (TS4-Stecker, 36 Stk) | Quelle für 1 Stk; der EK von 360 € an der Position ist nicht belastbar | Pumpenhändler ohne Login; Websuche oder Preisanfrage nötig |

### Belegte Angebote und Spuren mit Links

**#49746 Trina (live bestätigt bei sun.store, 11:10)**
| Angebot | Netto-EK | verfügbar | Mindestmenge | Lager | Lieferzeit | Bewertung |
|---|---|---|---|---|---|---|
| [TSM-500 NEG18R.28 MC4 EVO2](https://sun.store/de/product/trina-tsm-500-neg18r28-485-510-1500v-black-frame-mc4-evo2-46572) | 60,11 € | 2 Stk | 1 | Spanien | 1 Tag | **Teilmenge belegt** (Gesamt 120,22 €) |
| [TSM-500 NEG18R.28 TS4-Stecker](https://sun.store/de/product/trina-tsm-500-neg18r28-485-510-1500v-black-frame-ts4-46560) | 66,50 € | 792 Stk | 36, nur Paletten | Ungarn | 1 Tag | passt nicht (Mindestmenge, anderer Stecker) |

Supabase-Spuren ohne belegten Bestand (Auswahl):
- [ACTEC 69 €](https://actec.eu/de/trina-vertex-s-500w-glas-glas-black-frame-tsm-500neg18r-28.html)
- [Europe Solar Shop 73,95 €](https://www.europe-solarshop.com/trina-tsm-500neg18r-28)
- [7SUN CZ 79,91 €](https://7sun.cz/produkt/modul-trina-vertex-s-tsm-500neg18r-2-bf/)
- [JM Tech SK 99,63 €](https://www.jmtech.sk/fotovoltaicky-solarny-panel-trina-500wp-vertex-s-tsm-500neg18r-28-cierny-ram)
- Ausgeschlossen, weil laut Shop nicht lieferbar: [PVhurt.de](https://pvhurt.de/produkt/trina-500w-vertex-s-tsm-500neg18r-28/), [ClimaVerd](https://store.climaverd.com/product/trina-solar-tsm-500neg18r-28-vertex-s/), [leo-energy](https://leo-energy.de/products/trina-solar-tsm-500neg18r-28-vertex-s-glas-glas-mc4-evo-2).

**M-2026-1768 Deye**
- [sun.store 360 € netto, ab 12 Stk](https://sun.store/de/product/deye-sun-5k-g06p3-eu-bm2-p1-56097)
- Spuren: [Solartech 518 €](https://solartech.eu/products/deye-sun-5k-g06p3-5kw-prosumer-grid-connected-inverter), [ThuisAccuDirect 604,92 €](https://thuisaccudirect.nl/nl-nl/products/deye-sun-5k-g06p3-eu-bm2-p1), [Casali](https://casali-energy.com/en/products/745e9b91-7345-4f31-8a10-f4cd192d36f1/deye-sun-5k-g06p3-eu-bm2-p1) (Passwort fehlt)

**M-2026-1769 JA Solar**
- Spuren ohne belegten Bestand: [PVsklep 66,15 €](https://pvsklep.pl/produkt/ja-solar-545w-bifacial-sf-jam72d30-545-mb/) (laut Shop „Brak w magazynie“), [Soltech Shop 66,68 €](https://soltechshop.de/de_DE/p/Solarmodul-JA-Solar-545-JAM72D30-545-MB-Bifacial-SF/2241) (Login scheitert), [Amon Ra 78,48 € brutto](https://amonraenergy.eu/produkt/%D1%81%D0%BE%D0%BB%D0%B0%D1%80%D0%BD%D0%B8-%D0%BF%D0%B0%D0%BD%D0%B5%D0%BB%D0%B8-ja-solar-545w-bifacial-jam72d30-545-mb), [WCC Solar 99 €](https://www.wccsolar.net/de/Solarpanel-JA-545W-Halbzelle-bifazial/) (Captcha)

**#49747 Axitec**
- Spuren: [solarpowerde.com](https://www.solarpowerde.com/product/axitec-energy-axiworldblackpremium-xl-ac-375m-60v-monokristallines-photovoltaikmodul-375-w-art-ac-375m-60v/) (Server-Fehler), [secondsol AC-375MH/120V](https://www.secondsol.com/de/anzeige/34472)
- [autoconsumosolar AC-380MH/120V](https://www.autoconsumosolar.es/shop/axitec-energy-gmbh-co-kg-axitec-axipremium-xl-hc-blk-ac-380mh-120v-23290): Seite nicht mehr vorhanden (404)
- Technischer Vergleich: siehe `einkauf-pruefliste-und-preisanfragen-2026-11-04.md`

## VPS
- Browser-Worker: 20 Slots konfiguriert, im Pilot höchstens 10 gleichzeitig.
- Keine Abstürze oder Neustarts im Pilot.
- Update auf Prüfwert fe4f1c98a9cd71aa eingespielt.
- CPU und RAM: Werte aus `/root/pilot/messung.log` stehen noch aus.
- Auffällig: Die Preisworker 1–6 haben 244–271 Neustarts durch den Wächter (Neustart nach 10 Minuten ohne Logzeile). Der Browser-Worker ist nicht betroffen. Die Umstellung auf ein Lebenszeichen ist ein eigener Vorschlag und braucht deine Freigabe.
- Lasttest mit 20 Browsern: erst nach Freigabe.

## Liste für Ace: gescheiterte Logins bei Pilot-Marken (32)
Ursache Nummer eins: **Passwort seit dem Schlüsselwechsel unlesbar.** Es muss neu eingetragen werden (Lieferanten → Zugangsimport oder „Zugänge erfassen“). Captcha- und 403-Sperren werden nicht umgangen.

| # | Lieferant | Shop | Marken (Pilot) | Fehler | Was tun |
|---|---|---|---|---|---|
| 1 | 0-C02.it | 0co2.it | Axitec, Deye, DMEGC, Grundfos, JA Solar, Trina | Shop meldet: Accesso non riuscito (Zugangsdaten falsch) | in Importdatei (Aces neue Daten) – nach Import Anmeldetest abwarten |
| 2 | Solar Energy Point | solarenergypoint.it | Axitec, JA Solar, Trina | Login ok, Suche zeigt Captcha | nur manuell nutzbar (Captcha/403, wird nicht umgangen) – ggf. Lieferant um Freigabe bitten |
| 3 | Z-ECOENERGY | b2b.z-ecoenergy.com | Deye | Anmeldung nicht bestätigt · Passwort unlesbar | Passwort neu eintragen (alter Eintrag nach Schlüsselwechsel unlesbar) |
| 4 | 3Buy Solar | buy-solar.online | Deye | Passwortfeld leer · Passwort unlesbar | Passwort neu eintragen (alter Eintrag nach Schlüsselwechsel unlesbar) |
| 5 | Solarity s.r.o. | solarity.shop | Deye | Anmeldung nicht bestätigt · Passwort unlesbar | Passwort neu eintragen (alter Eintrag nach Schlüsselwechsel unlesbar) |
| 6 | TOTAL ENERGO | total-energo.com.ua | Deye | CSRF-Fehler (Ukraine, außerhalb EU) · Passwort unlesbar | Ukraine = außerhalb EU – Zugang deaktivieren |
| 7 | Panpower | panpower.eu | Deye, DMEGC, JA Solar, Trina | Shop antwortet 403 | nur manuell nutzbar (Captcha/403, wird nicht umgangen) – ggf. Lieferant um Freigabe bitten |
| 8 | Bmenergy | bmenergy.nl | Deye, Grundfos, JA Solar, Trina | Anmeldung nicht bestätigt · Passwort unlesbar | Passwort neu eintragen (alter Eintrag nach Schlüsselwechsel unlesbar) |
| 9 | G-VOLT | b2b.gvolt.eu | Deye, JA Solar | Shop verlangt vor dem ersten Login ein neues Passwort · Passwort unlesbar | im Shop „Passwort vergessen“ → neues Passwort setzen und eintragen |
| 10 | GreenSun Germany | greensun-germany.com | Deye, JA Solar | kein Anmeldeformular gefunden · Passwort unlesbar | richtige Login-Seite als Shop-Adresse eintragen + Passwort neu eintragen |
| 11 | WCC Solar | wccsolar.net | Deye, JA Solar | Captcha · Passwort unlesbar | nur manuell nutzbar (Captcha/403, wird nicht umgangen) – ggf. Lieferant um Freigabe bitten |
| 12 | Techno Sun | b2b.technosun.com | Deye, JA Solar, Trina | kein Anmeldeformular gefunden · Passwort unlesbar | richtige Login-Seite als Shop-Adresse eintragen + Passwort neu eintragen |
| 13 | Soltech Shop | soltechshop.de | Deye, JA Solar, Trina | Anmeldung nicht bestätigt · Passwort unlesbar | Passwort neu eintragen (alter Eintrag nach Schlüsselwechsel unlesbar) |
| 14 | Chooseax House | chooseax.com | Deye, Trina | kein Anmeldeformular gefunden · Passwort unlesbar | richtige Login-Seite als Shop-Adresse eintragen + Passwort neu eintragen |
| 15 | Vicoexport | vicoexport.com | DMEGC, JA Solar | Anmeldung nicht bestätigt · Passwort unlesbar | Passwort neu eintragen (alter Eintrag nach Schlüsselwechsel unlesbar) |
| 16 | Search4Solar | search4solar.com | DMEGC, JA Solar, Trina | Anmeldung nicht bestätigt · Passwort unlesbar | Passwort neu eintragen (alter Eintrag nach Schlüsselwechsel unlesbar) |
| 17 | AEG Market | aegmarket.com | JA Solar | Authentication failed · Passwort unlesbar | Benutzer/Passwort prüfen und neu eintragen |
| 18 | Amara NZero (IT) | amaranzero.it | JA Solar | Shop antwortet 403 · Passwort unlesbar | nur manuell nutzbar (Captcha/403, wird nicht umgangen) – ggf. Lieferant um Freigabe bitten |
| 19 | EcoABM | ecoabm.pl | JA Solar | Captcha nach dem Absenden · Passwort unlesbar | nur manuell nutzbar (Captcha/403, wird nicht umgangen) – ggf. Lieferant um Freigabe bitten |
| 20 | Libra Energy | shop.libra.energy | JA Solar | Seite lädt nicht (Zeitüberschreitung) · Passwort unlesbar | Shop-Adresse prüfen (Seite lädt nicht) |
| 21 | ELEKTRA (kontaktuj.pl) | kontaktuj.pl | JA Solar, Trina | kein Anmeldeformular gefunden · Passwort unlesbar | richtige Login-Seite als Shop-Adresse eintragen + Passwort neu eintragen |
| 22 | NATEC | natec.com | JA Solar, Trina | Shop meldet: unbekannte E-Mail-Adresse · Passwort unlesbar | Benutzer/Passwort prüfen und neu eintragen |
| 23 | Pesasun | pesasun.com | JA Solar, Trina | Captcha nach dem Absenden · Passwort unlesbar | nur manuell nutzbar (Captcha/403, wird nicht umgangen) – ggf. Lieferant um Freigabe bitten |
| 24 | Soltech Group | sklepsoltech.pl | JA Solar, Trina | kein Anmeldeformular gefunden · Passwort unlesbar | richtige Login-Seite als Shop-Adresse eintragen + Passwort neu eintragen |
| 25 | Synapsun Trade | synapsun.com | JA Solar, Trina | kein Anmeldeformular gefunden · Passwort unlesbar | richtige Login-Seite als Shop-Adresse eintragen + Passwort neu eintragen |
| 26 | Wsolar.Shop | wsolar.shop | JA Solar, Trina | Captcha · Passwort unlesbar | nur manuell nutzbar (Captcha/403, wird nicht umgangen) – ggf. Lieferant um Freigabe bitten |
| 27 | CCL Solar | cclsolar.eu | Trina | Seite lädt nicht (Zeitüberschreitung) · Passwort unlesbar | Shop-Adresse prüfen (Seite lädt nicht) |
| 28 | Ekosolar | ekosolar.com.pl | Trina | kein Anmeldeformular gefunden · Passwort unlesbar | in Importdatei (Aces neue Daten) – nach Import Anmeldetest abwarten |
| 29 | Energetik | energetik.si | Trina | Anmeldung nicht bestätigt · Passwort unlesbar | Passwort neu eintragen (alter Eintrag nach Schlüsselwechsel unlesbar) |
| 30 | Libero Tech | liberotech.it | Trina | kein Anmeldeformular gefunden · Passwort unlesbar | richtige Login-Seite als Shop-Adresse eintragen + Passwort neu eintragen |
| 31 | Energy3000 | shop.energy3000.com | Trina | Anmeldung nicht bestätigt · Passwort unlesbar | Passwort neu eintragen (alter Eintrag nach Schlüsselwechsel unlesbar) |
| 32 | Solfinity | solfinity.pl | Trina | Captcha · Passwort unlesbar | nur manuell nutzbar (Captcha/403, wird nicht umgangen) – ggf. Lieferant um Freigabe bitten |

## Offene Freigaben und Schritte
1. **Veröffentlichen**, damit 2cdb55b (exakte Supabase-Treffer) und 278967e (Teilmengen) aktiv werden.
2. **Importdatei mit 9 neuen Zugängen** aus Aces Liste hochladen (Datei wurde separat geschickt).
3. **Preisanfragen #49747:** persönliche Ansprechpartner eintragen; die Entwürfe sind fertig.
4. **Websuche je Kandidat:** In der Karte gibt es dafür den Knopf „Websuche“. Er läuft über die vorhandene Kostensperre und wurde im Pilot bewusst nicht ausgelöst.
5. **Datenbank-Migration** für eigene Spalten des Beschaffungsauftrags (statt Ablage im summary): Vorschlag folgt, nur mit Freigabe.
