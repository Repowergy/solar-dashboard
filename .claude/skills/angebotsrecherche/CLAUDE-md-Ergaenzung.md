## Angebotsrecherche (in die CLAUDE.md des Projekts einfügen)

- Bei jeder Preisanfrage, EK-Suche oder Bezugsquellen-Frage den Skill `angebotsrecherche` verwenden (`.claude/skills/angebotsrecherche/SKILL.md`).
- Immer zuerst Supabase (`solarics-produktdaten`, View `offers_usable`), dann Web.
- Ergebnisse landen in `recherche/`: `.json` (Daten), `.html` (Report mit Diagramm), `.csv`, `.md` (Zusammenfassung).
- Deutschland nur Info, Casali gesperrt, nur aktive Angebote mit Direktlink, keine Rückfragen – immer mit konkretem EK netto.
- Funde immer in die Supabase zurückschreiben (`bezugsquellen`, `scrape_angebote_roh`, `wettbewerbspreise`, `lieferanten_kandidaten`), nie direkt in `offers`.
- Registrierung bei einem Lieferanten nötig → sofort Nachricht an Damla, nie selbst registrieren.
- Die Automatik bei Anfrage-Eingang ist in `AUFTRAG-Automatik.md` beschrieben.
