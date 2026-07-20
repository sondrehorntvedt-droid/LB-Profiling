# Lindebergs Profiling Datenbanken — Gesamtübersicht

Zentrale, **maschinenlesbare Datenbanken für das gesamte Profiling-Modul** — alle vier Abteilungen. Zweck: das System muss bei Hunderttausenden Patienten **jeden Test- und Messwert erkennen und einordnen** können, konsistent über alle Patienten.

## Struktur
Alle Datenbanken gesammelt in **einem** Ordner (`Datenbanken/`); die Quell-Dokumente (Docx, PPT, PDFs, App) bleiben in den jeweiligen Abteilungsordnern.
```
Profiling Datenbanken/
├── OST + PHY Profiling/     → Quell-Material Physio/Osteo + die App + Fließtext-DB
├── TRA Profiling/           → Quell-Material Training
├── VM Profiling/            → Quell-Material Vitalmedizin (Muster-PDFs)
└── Datenbanken/             ← ALLE Datenbanken hier gesammelt
    ├── OST + PHY Datenbanken/          → klinische Tests (Physio + Osteo) — strukturiert
    ├── TRA Datenbanken/                → Bewegungsprofiling (Training) — strukturiert
    ├── VM Datenbanken/                 → Labor · Genetik · Urin · Dunkelfeld — strukturiert
    └── Fließtext-Routinen (Referenz)/  → die ausführliche klinische Prosa dahinter
```

## Zwei Ebenen (bewusst, keine Doppelung)
1. **Strukturierte Kataloge** (`… Datenbanken/`): maschinenlesbar, **ein Eintrag je Test/Wert** — für die automatische Einordnung eingehender Befunde.
2. **Fließtext-Routinen (Referenz)**: die **detaillierte klinische Beschreibung** hinter den Katalogen — Screen → Provokation → Re-Test → Profil, **beste Ausführung**, **Autoritäten/Quellen** (Advisory Board), Diktat-Vorlagen — **plus** Inhalte ohne Tabellen-Pendant: Osteo-Kurzroutine (Fossum GOA), spezifische Osteo-Tests, Triage & Doku, Gesamtbefund-Logik, DNA-Panels-Doku, Neuro-Referenz.

> Die App (`OST + PHY Profiling/Lindebergs Profiling App/`) ist **das laufende Modul** (Produkt), keine Datenbank — sie bleibt im Abteilungsordner.

## Inhalt je Abteilung
| Abteilung | Datenbanken | Einträge |
|---|---|---|
| **OST + PHY** | Ortho-Basistests · Safety · Neuro-Screening · Systemcheck · Typologie & Ursache-Folge-Ketten · Lindebergs-Way-Satelliten | 66 · 30 · 57 · 17 · (6+4+3+34) · 12 |
| **TRA** | ROM-Normwerte · Funktionelle Analyse & Motorik · Geräte-Diagnostik | 15 · (4+3) · 9 |
| **VM** | Blut · Mikrobiom · Urin · Genetik/DNA · Dunkelfeld | 66 · 16 · ~17 · 128 · 6 |

## Zwei Datentypen
1. **Test-Kataloge** (OST/PHY/TRA): Test → Region/Gruppe → Durchführung → Positiv-Kriterium → ICD-10/Evidenz. Ergebnis pro Patient = auffällig / unauffällig / grenzwertig.
2. **Wert-Kataloge** (VM): Parameter → Einheit → Referenz → Optimum → Kategorie → System. Ergebnis pro Patient = Messwert + Datum; Einordnung (Ampel) kommt aus dem Katalog.

## Prinzip
Ein Patientenbefund ist nur noch eine Liste `id → Ergebnis (+ Datum + Therapeut)`. Alles Weitere — Referenz, Bedeutung, Zuständigkeit, Einordnung — kommt aus dem Katalog. So bleibt die Bewertung über alle Patienten identisch und der Verlauf vergleichbar.

## ⚠️ Ehrlichkeit
- **Nichts erfunden.** Alle Einträge sind direkt aus dem funktionierenden Profiling-Modul extrahiert (identisch zur App).
- **Referenzbereiche/Normwerte** stammen aus validierten Quellen; wo im Quellmaterial offen (z. B. einige TRA-Schulter-/Hüft-Normwerte, Griffkraft-Perzentile), ist das als „offen" markiert → mit Daniel/Sondre klären.
- **Vollständige Laborkataloge** (alle IMD-Analyte, komplette Nordic-Genliste) werden aus den offiziellen Laborlisten in dasselbe Schema eingefüllt.
- Später: `synonyme`/`rsid` für Import-Matching, Genotyp-Deutung, Gen↔Labor-Kopplung.

## Quelle
Strukturierte Kataloge extrahiert aus `OST + PHY Profiling/Lindebergs Profiling App/index.html` (das lauffähige Modul). Die ausführlichen Fließtext-Routinen liegen als Referenz-Ebene daneben: `Datenbanken/Fließtext-Routinen (Referenz)/`.
