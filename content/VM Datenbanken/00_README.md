# Lindebergs Profiling — Datenbanken

Maschinenlesbare **Referenz-Datenbanken** für das Profiling-Modul. Zweck: das System muss **jeden eingehenden Mess- oder Genwert erkennen und einordnen** können — unabhängig davon, von welchem Patienten oder Labor er kommt. Skaliert auf Hunderttausende Patienten: pro Wert **eine** Definition, an der jede Messung gemessen wird.

## Prinzip
- Jede Datei ist ein **Katalog aller möglichen Werte** einer Quelle (Blut, Mikrobiom, Urin, DNA, Dunkelfeld).
- Ein Patientenbefund ist dann nur noch eine Liste von `parameter_id → Messwert (+ Datum)`. Referenzbereich, Einheit, Kategorie, System und Bedeutung kommen **aus dem Katalog**, nicht aus dem Befund.
- So bleibt die Einordnung (grün/gelb/rot, Zuständigkeit, Erklärung) über alle Patienten **konsistent**.

## Dateien
| Datei | Inhalt | Stand |
|---|---|---|
| `01_Labor_Blut.md` | Blut-Analyte (IMD Berlin) | Seed aus Sondres Befund |
| `02_Labor_Mikrobiom.md` | Mikrobiom-Parameter (Biovis) | Seed aus Sondres Befund |
| `03_Labor_Urin.md` | Urin (pH-Tagesprofil · Salz/Konzentration · Teststreifen) | Struktur + Referenzen |
| `04_Genetik_DNA.md` | alle Gene der dnalife®/Nordic-Tests | 127 Gene aus den Musterreports |
| `05_Dunkelfeld.md` | Beobachtungs-Kernbereiche (qualitativ, kein Messwert) | vollständig |

## Feld-Schema — Laborwert (Blut/Mikrobiom/Urin)
| Feld | Bedeutung |
|---|---|
| `id` | eindeutiger Slug (stabil, für Referenzen) |
| `parameter` | Anzeigename |
| `synonyme` | alternative Schreibweisen, damit Importe aus verschiedenen Laboren gematcht werden *(zu ergänzen)* |
| `einheit` | Maßeinheit |
| `referenz_von` / `referenz_bis` | Laborreferenz (leer = einseitig; „≥ x" / „≤ x") |
| `optimum_von` / `optimum_bis` | funktioneller Zielbereich (Functional Medicine), falls bekannt |
| `kategorie` | klinische Gruppe (Lipide, B-Vitamine, Toxische Metalle …) |
| `ifm_system` | IFM-Matrix-Knoten (Assimilation · Defense & Repair · Energy · Biotransformation · Transport · Communication · Structural Integrity) = **Zuständigkeit** |
| `bedeutung` | 1-Satz-Erklärung: was misst der Wert, warum wichtig |
| `quelle` | Labor (IMD Berlin · Biovis · …) |

**Ampel-Logik (im System):** außerhalb `referenz` → **rot**; innerhalb Referenz, aber außerhalb `optimum` → **gelb/orange**; im Optimum → **grün**. „Referenz ≠ Optimum" ist der Functional-Medicine-Kern.

## Feld-Schema — Gen (DNA)
| Feld | Bedeutung |
|---|---|
| `symbol` | Gen-Symbol (HGNC) |
| `varianten` | getestete SNP(s)/Variante(n), Schreibweise wie im Report |
| `rsid` | rs-Nummer(n), soweit im Report angegeben *(zu ergänzen)* |
| `tests` | in welchen dnalife®/Nordic-Panels enthalten |
| `kategorie` | biologischer Bereich (Methylierung, Entgiftung …) |
| `funktion` | was macht das Gen (Genotyp-Deutung folgt separat) |

## ⚠️ Ehrlichkeitshinweis (wichtig)
- **Referenzbereiche werden NICHT erfunden.** Der aktuelle Seed enthält, was aus echten Befunden validiert ist (Sondres IMD/Biovis-Werte, die dnalife-Musterreports). Der **vollständige Analyt-Katalog** (alle IMD-Parameter, die komplette Nordic-Genliste) wird aus den **offiziellen Laborkatalogen** in genau dieses Schema eingefüllt — die Struktur steht, die Werte kommen vom Labor.
- `synonyme` und `rsid` sind für robustes Import-Matching gedacht und werden beim Anbinden der Labore ergänzt.
- Genotyp-Auswirkung je Gen und die Kopplung Gen↔Laborwert folgen als eigener Schritt; Supplement/Ernährung bewusst NICHT hier.

## Verhältnis zu `Lindebergs Profiling DB/`
`Lindebergs Profiling DB/` = die **klinische Diagnostik-Routine** (Safety, Ortho/Neuro-Tests, Osteo, TRA, Gesamtbefund) als Fließtext/Anleitung.
`Lindebergs Profiling Datenbanken/` = die **Wert-Kataloge** (Labor/Gene), gegen die reale Messungen eingeordnet werden. Beides speist später dieselbe Supabase.
