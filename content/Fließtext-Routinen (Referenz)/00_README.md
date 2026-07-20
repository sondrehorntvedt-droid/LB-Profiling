# Lindebergs Profiling — Datenbank

Diese Ordner sind die **saubere, geordnete Fassung** der Lindebergs-Diagnostik.
Sie werden später **die Datenbank**, auf die das Coding zugreift. Die Original-Dateien (.docx/.pptx/.xlsx/.pages) bleiben unangetastet.

## Worum es geht — und worum nicht

**Profiling = reine Diagnostik.** Ein standardisierter Vorgehensplan, mit dem *jeder* Lindebergs-Therapeut zum *gleichen, hohen* Ergebnis kommt.
**Nicht** Teil davon: Behandlungstechniken (HVLA, MET, Massage …). Diagnostik → Profil → Therapieplan. Das Behandeln ist ein anderes Modul.

**Drei Leitprinzipien (gelten für jede Datei):**
1. **Höchster fachlicher Standard** — Messlatte: die Besten der Welt.
2. **Einheitlich** — egal ob Therapeut A, B oder C: identische Diagnostik, identische Doku. Der Patient erlebt überall dasselbe hohe Niveau.
3. **Einfach & leicht zu dokumentieren** — wenig, aber genau; Diktat-first.

## Vier Abteilungen, ein Modul, eine gemeinsame Klammer

| Kürzel | Abteilung | Routine | Zeit |
|---|---|---|---|
| **PHY** | Physiotherapie | READ Schritt 1–2 + **Lindebergs Way** (Satelliten) | 5–10 Min |
| **OST** | Osteopathie | READ Schritt 1–2 + **Osteo-Routine (Fossum GOA)** + spezifische Tests | 20–25 Min |
| **TRA** | Medizinisches Training | **Basis Bewegungsprofiling** (7 Schubladen) | 60 Min |
| **VM** | Vitalmedizin | Labor · Mikrobiom · Genetik · Dunkelfeld, strukturiert nach **IFM-Matrix** | — |
| **◎** | **Gesamtbefund** | **abteilungsübergreifende Klammer** → `07_Gesamtbefund.md` | Übergabe |

Die vier Abteilungen dürfen in **Format und Vorgehen unterschiedlich** sein — sie arbeiten unterschiedlich.
Zusammengehalten werden sie durch dreierlei: **geteilte Felder** (Haltungstyp · Somatotyp · Druckgradient),
**eine gemeinsame Denkweise** (Summe statt Einzeltest) und **den Gesamtbefund**.

**Dieselbe Logik, drei Vokabulare** — das ist der Schlüssel zum gegenseitigen Verständnis:

| Abteilung | Wie sie es nennt |
|---|---|
| OST | Fossums **AGR** (Area of Greatest Restriction) — der „hidden driver" gegenüber der ACP |
| PHY | **Satellit** — der Treiber liegt oft nicht dort, wo es weh tut |
| TRA | **„Jeder Test ist nur EIN Indikator"** · **„¾ aller Indikatoren sollten zu einer Hypothese passen"** |
| VM | **Referenzbereich ≠ Optimum** — ein Wert allein trägt keine Aussage |

## Die READ-Routine = 5 Schritte (10–25 Min) — PHY & OST

> Vorher schon erledigt: Anamnese (7 Faktoren), Befunde, Vitalwerte (RR/Puls/HRV), Skaneca 3D (Haltung & Somatotyp).

| Schritt | Was | Ordner/Datei | PHY | OST |
|---|---|---|---|---|
| **1. SAFETY** | Dürfen wir behandeln? (Fraktur · obere HWS · Neuro-Red-Flag · viszeral) | `01_Safety.md` | ✅ | ✅ |
| **2. BASISTESTS** | Betroffene Region klären. *Neuro steckt hier drin.* Pro Region: Screen → Provokation → Re-Test | `02_Basistests/` (1 Datei je Region) | ✅ | ✅ |
| **◐ TYPOLOGIE** | Inspektion im Stehen: Somatotyp · Haltungstyp · Druckgradient — **geteilt mit TRA** | `Referenz/Ursache_Folge_Ketten.md` | ✅ | ✅ |
| **3a. LINDEBERGS WAY** | Osteopathischer Satelliten-Screen um die Region (der „hidden driver") | `03_LindebergsWay_Satelliten/` | ✅ | (in 3b enthalten) |
| **3b. OSTEO-ROUTINE** | Ganzkörper-Kurzscreen (Stehen→Sitzen→Bauch→Rücken) | `04_Osteo_ShortRoutine.md` | — | ✅ |
| **4./5. TRIAGE & DOKU** | akut/chronisch, kompensiert?, Weiterleitung, Diktat-Doku | `05_Triage_und_Doku.md` | ✅ | ✅ |

## TRA — Basis Bewegungsprofiling (60 Min)

Eigene Routine, eigenes Format → **`06_TRA_Bewegungsprofiling.md`**.
7 Schubladen: Bewegungsanamnese · Posturologie & Somatotypologie · Körperkomposition ·
Funktionelle Bewegungsanalyse · Isolierte Bewegungsanalyse/ROM · Motorische Kontrolle & Stabilität · Kraftdiagnostik.
Dort auch: das **Layer-Modell** (Position → Systemzustand → Pattern → Performance → Output),
die **Geräte-Diagnostik** (9 Geräte) und die **Produkt-Roadmap** (UX · OX · WS · Return-to-Activity/Sport).

## Der rote Faden (immer gleich)

**Nicht jeden Test einzeln bewerten.** Aus der **Summe** entsteht ein Profil:
- **Wo tut es weh?** (Symptom-Region) → **Wo sitzt die größte Einschränkung?** (der eigentliche Treiber)
- Behandelt man den Treiber probatorisch und es bessert sich sofort → *das* ist die Ursache.

## Datenfelder pro Test (Schema fürs Coding)

Jeder Test = eine DB-Zeile mit:

| Feld | Inhalt |
|---|---|
| `name` · `region` · `phase` · `spur` | Zuordnung (Physio/Osteo) |
| `screen_gruppe` | Muskel/Sehne · Kapsel/Band/Gelenk · Neuro |
| `ausgangslage` · `durchfuehrung` · `positiv` | Ablauf & Befund |
| `struktur` · `icd10` | Struktur-Hypothese + Diagnose |
| **`quelle`** | **Autorität/Schule** (→ `Referenz/Advisory_Board.md`) |
| **`best_execution`** | der eine Feinpunkt für korrekte Ausführung |
| **`video`** | Platzhalter — später Demovideo der besten Ausführung |
| `evidenz` | A / B / C — *getrennt* von der Autorität bewertet |
| `zeit_sek` | Dauer |

## Advisory Board — der Qualitätsanker
Die Tests sind nicht beliebig gewählt, sondern die **etablierten Tests der maßgeblichen Autoritäten in bester Ausführung** — Osteo-Routine nach **Fossum (GOA)**, Manualtherapie nach **Cyriax/Kaltenborn/Maitland**, MET/Counterstrain nach **Mitchell/Jones**, Neurodynamik nach **Butler** usw. Vollständige Zuordnung: `Referenz/Advisory_Board.md`.

## Vision (wohin es führt)
1. **Auto-Vorschlag:** Aus Anamnese + Befunden schlägt das System die passenden Testbatterien vor — welche **Safety**-Tests, welche **Ortho/Neuro**-Tests je Körperregion, dann die **Osteo-Routine**.
2. **Video pro Test:** jeder Test mit kurzem Demonstrationsvideo (beste Ausführung).
3. **KI-Agenten:** laufen kontinuierlich über die DB und verifizieren jeden Test (v.a. C) gegen die neueste Studienlage.

## Referenz (Nachschlagen, nicht Teil der Diagnostik-Routine)

- `Referenz/Advisory_Board.md` — **Autoritäten-Referenz**: welcher Test geht auf wen zurück
- `Referenz/Neuro_Referenz.md` — Myotome/Dermatome/Reflexe zum Nachschlagen
- `Referenz/Theorie/` — Hintergrund zur Osteo-Routine: Zink, Littlejohn, Posturologie, Somatotypen *(optional)*
- *(Weiterleitung OST/PHY: nur als Triage-Randnotiz in `05_Triage_und_Doku.md` — keine Techniken.)*

## Qualität vor Quantität

Jeder Test bekommt ein Feld `evidenz` = **A** (gut belegt) / **B** (klinisch etabliert) / **C** (erfahrungsbasiert). Der spätere KI-Agent prüft gezielt die C-Tests gegen die neueste Studienlage. Tests ohne Aussagekraft fliegen raus. **Autorität ≠ Evidenz** — beides wird getrennt geführt.

## Dateiübersicht

| Datei | Inhalt |
|---|---|
| `00_README.md` | dieses Dokument |
| `01_Safety.md` | Schritt 1 — gilt für PHY, OST **und** TRA |
| `02_Basistests/` | Schritt 2 — 12 Regionen + `00_Regionsauswahl.md` |
| `03_LindebergsWay_Satelliten/` | Schritt 3a — Satelliten je Region (PHY) |
| `04_Osteo_ShortRoutine.md` | Schritt 3b — Fossum GOA (OST) |
| `04b_Spezifische_Osteo_Tests.md` | Schritt 3c — Schublade spezifische Osteo-Tests |
| `05_Triage_und_Doku.md` | Schritt 4/5 |
| **`06_TRA_Bewegungsprofiling.md`** | **TRA — Basis Bewegungsprofiling, Geräte, Roadmap** |
| **`07_Gesamtbefund.md`** | **abteilungsübergreifende Klammer — Konvergenz-Themen** |
| `Referenz/Advisory_Board.md` | Autoritäten-Referenz |
| `Referenz/Neuro_Referenz.md` | Myotome/Dermatome/Reflexe |
| `Referenz/Ursache_Folge_Ketten.md` | Ursache-Folge-Ketten (*Denkhilfe, keine Kausalität*) |

## Stand (Datenbank v2 — Grundlage fürs Coding)

- ✅ **PHY/OST:** Safety · Basistests alle 12 Regionen · Lindebergs Way alle Regionen · Osteo-Routine · Spezifische Osteo-Tests · Triage & Doku · Neuro-Referenz · Advisory Board · Ursache-Folge-Ketten
- ✅ **TRA:** Basis Bewegungsprofiling vollständig (`06_`) inkl. Normwerte, Score-Kriterien, Geräte-Diagnostik, Roadmap
- ✅ **Gesamtbefund:** abteilungsübergreifende Konvergenz-Themen (`07_`)
- ✅ **VM:** im Prototyp gebaut (IFM-Matrix · 82 Werte · Genetik · Zirkel) — **noch nicht als DB-Datei ausgelagert**
- ⏳ **Offen:**
  - **VM als DB-Datei** (`08_Vitalmedizin.md`) auslagern
  - finales Doku-Feldschema beim Coding mit Supabase
  - Evidenz-Tiers je Test durch KI-Agent verifizieren
  - **Normwert-Lücken TRA** (Hüft-Abduktion, Schulter-Flexion/Horizontale Abduktion, Griffkraft-Perzentile) → Daniel
  - **7R vs. 8R** klären (PPT-Folien 13–14 listen 8 unter der Überschrift „Unsere 7 R'S"; VM mappt IFM auf 7R)
  - **Hypothese Haltungstyp ↔ ISA** bestätigen oder verwerfen (siehe `07_Gesamtbefund.md`)
  - Geräte-Schnittstellen (Reihenfolge nach Hebel: Mobee → Vald DynaMo → Scaneca-Export)

## ⚠️ Vor dem Teilen mit dem Team

Der Prototyp enthält **Sondres echte Daten**: Scaneca-Scan (18.02.2025) und 82 Laborwerte (IMD Berlin, biovis, Genetik).
Beides ist bewusst drin — es macht das Modul beim Bauen konkret. **Vor einer Weitergabe gegen anonyme Demodaten tauschen.**
