# Lindebergs Profiling & Behandlungsdoku — Technik-Übergabe

> **Zweck dieses Dokuments:** dieser Baustein ist der **medizinisch-klinische Teil**, entwickelt von Sondre Horntvedt (Osteopath/Physio/HP) mit KI-Unterstützung. Er soll **sauber an das Technik-Team (Sven, Julian, Vitali)** übergeben und in **Lindebergs OS** (Supabase/Vercel) integriert werden. Medizinische Logik + Inhalte + Datenbanken = unser Teil; Backend, Persistenz und die echten Modul-Schnittstellen = Technik-Team.

## 1. Was ist enthalten
- **`index.html`** — Single-File-Prototyp (kein Build, keine Dependencies). Lokal via `serve.py` (no-cache) auf Port 8777. Reines HTML/CSS/JS, in Lindebergs OS als Komponente zu portieren.
- **`Datenbanken/`** (eine Ebene höher) — die **maschinenlesbaren Seed-Kataloge** (Markdown-Tabellen), Single Source of Truth:
  - `OST + PHY Datenbanken/` (Ortho, Safety, Neuro, Typologie/Ketten, Lindebergs-Way, **07 Viszeral**, **08 Kraniell**)
  - `TRA Datenbanken/` · `VM Datenbanken/` (Blut/Mikrobiom/Urin/DNA/Dunkelfeld)
  - **`Behandlung & Abrechnung Datenbanken/`** (KeyResults 7R · KeySteps→Abrechnungsziffer · ICD-10 · HP-Ziffern · Behandlungs-Coverage) — aus `Abrechnungsziffern Kopie.xlsx`
  - `Fließtext-Routinen (Referenz)/` (Prosa-Detailebene + Advisory Board)

## 2. Datenmodell (zum Nachbauen im Backend)
- Ein **State-Objekt `S`** hält die Sitzung (Track, Step, Marks, Befunde). Alle Kataloge sind **Konstanten** oben in `index.html`.
- **Kern-Kataloge:** `STEPS`/Tracks · `GOA` (osteo Screening-Ablauf) · **`OSBEFUND`** (osteopathischer Befundbogen, Output-Schema) · **`STRUKTUR`** (Region × Knochen/Gelenke·Muskeln/Weichteile·Organe — gemeinsam mit Doku-Modul) · `VMW`/`DNA_PANELS`/`VMGENE` (Vitalmedizin) · `CHAINS` (Ursache-Folge) · `REGIONS`/`NEURO` (Basis).
- **Persistenz-Prinzip (für Supabase):** ein Patientenbefund = Liste **`id → Ergebnis (+ Datum + Therapeut)`**. Referenz/Bedeutung/Zuständigkeit/Ampel kommen aus dem Katalog → über alle Patienten konsistent, Verlauf vergleichbar.

## 2b. Modul-Landkarte (wichtig — Abgrenzung)
| Modul | Status | Rolle |
|---|---|---|
| **Anamnese** | gebaut, gut | Ziel (Objective), Symptome, Verletzungen, Stadium |
| **Diagnosemodul** | gebaut, gut | führt die **ICD-10-Diagnosen** des Patienten |
| **Profiling** | *dieses Modul* | Untersuchung → **Befund** (somat. Dysfunktionen, AGR, Gewebe) → **Diagnose-Vorschlag** + **Behandlungsbedarf** + Verlauf |
| **Dokumentation** | separat, später | Behandlungsplan: Bundles → **Key Steps (Technik)** → **Abrechnungsziffer** → Doku |

**Grenze:** Profiling **diagnostiziert und bestimmt den Behandlungsbedarf** — es legt **keine Technik und keine Abrechnung** fest. Die Technik wählt der Therapeut im **Doku-Modul**.

**Zwei automatische Übergaben aus dem Profiling:**
1. **→ Diagnosemodul:** ICD-10-Diagnosen entstehen **automatisch** aus *Anamnese + eingescannten Befunden + Profiling* (Therapeut bestätigt die Arbeitsdiagnose, Rest = Differentialdiagnosen). Ziel: **kein separates Diagnostizieren**. Im Code: `ICDDX` (Region→Diagnosen), `DXREG` (Befundfeld→Region), `planRegions()`, `S.planDx`.
2. **→ Doku-Modul:** der **Behandlungsbedarf** (Strukturen/Regionen + AGR, gruppiert) als Vorlage für die Key Results. Im Code: `planBundles()`, `S.osb`, `S.osbAGR`.

## 3. Schnittstellen-Punkte (vom Technik-Team zu verdrahten)
**INPUT (in das Modul):**
- Anamnese & **Ziel** (Objective) + Triage-Stadium (akut/subakut/chronisch) → aus dem echten Anamnese-Modul.
- Patient (Alter, Geschlecht) → Risikoprofil.
- Labor-Importe (IMD/Biovis/Nordic — LDT/HL7/FHIR/CSV statt PDF-Abtippen); Geräte (Scaneca, Mobee/Mobee, Multiscan).

**OUTPUT / Persistenz (aus dem Modul):**
- **Befund-Snapshots** je Sitzung (Verlauf/Re-Test, Progression).
- **Behandlungsplan** (OKR): Ziel → Bundles (Strukturen) → Key Steps (Technik) → **Abrechnungsziffer** (aus KeySteps-DB) → **ICD-10** (Diagnose-Matching).
- Diktat/Doku-Text; Abrechnung (HP-Ziffern-Regeln: Faktor, Häufigkeit, „nicht kombinierbar mit").

**Verkettung (die Kette, die das Backend abbilden muss):**
`STRUKTUR/Region → Befund (Profiling) → Key Result (7R) → Key Step/Technik → Abrechnungsziffer + Preis → ICD-10`

## 4. Wichtig vor Team-Übergabe / Sharing
- **⚠ Demo-/Realdaten anonymisieren:** `fillScan()` (Sondres Scaneca 193/108.1…) und die VM-Musterwerte (Sondres IMD/Biovis, Tenex-Gene) durch anonymisierte Demo ersetzen.
- Referenzbereiche/Ziffern nie erfinden — vollständige Laborkataloge & Ziffern aus den offiziellen Quellen ins bestehende Schema einfüllen.
- Draft-markierte Inhalte (Viszeral 07, Kraniell 08, SBS-Benennung, Chapman-Koordinaten) sind von Sondre gegenzulesen, bevor produktiv.

## 5. Arbeitsteilung
| Wir (Sondre + KI) | Technik-Team (Sven/Julian/Vitali) |
|---|---|
| medizinische Logik, Test-/Befund-Schemata, Kataloge/Datenbanken, UX der klinischen Erfassung | Supabase-Schema + Persistenz, Auth/Rollen, echte Schnittstellen zu Anamnese/Doku/Abrechnung in Lindebergs OS, Labor-/Geräte-Importe, Deployment |
