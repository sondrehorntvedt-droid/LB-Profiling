# Schnittstelle: was das Profiling an die Folgemodule liefert

> **Modulgrenze (verbindlich, Sondre):** Das Profiling ist ein **rein
> diagnostisches Modul**. Es stellt fest, entscheidet *ob*, *was* und *wie
> intensiv* behandelt wird — mehr nicht.
> **Therapieplan** und **Behandlungsplan** sind **eigene, bereits bestehende
> Module.** Sie werden später nur **verknüpft**.
> → Im Profiling wird **kein** Behandlungsplan definiert und **keine** Technik
> gewählt. Diese Datei beschreibt ausschließlich die **Übergabe**.

---

## 1. Wer bekommt was

| Empfänger-Modul | Was das Profiling liefert |
|---|---|
| **Therapieplan** (Roadmap) | Welche Abteilungen nötig · Dringlichkeit · Belastbarkeit (→ Frequenz/Intensität) · Sicherheitsauflagen |
| **Behandlungsplan** (OKR) | **Key-Result-Kandidaten**: die markierten Strukturen/Regionen/Systeme mit Seite und Befundart |
| **Ergebnisse** (später) | Ausgangswerte für den Verlauf (ROM in Grad, Testergebnisse, Datum, Therapeut) |
| **Abrechnung** | ICD-10 aus den Basistests; die Ziffer folgt aus dem Key Step — **nicht hier** |

**Was das Profiling NICHT liefert:** Techniken (Key Steps), Sitzungszahl,
Terminplanung, Übungsauswahl. Das entscheiden die Folgemodule.

---

## 2. Abgleich Strukturkatalog ↔ OKR-Katalog (Stand 04.08.2026)

Geprüft: die Kürzel des Modul-Strukturkatalogs gegen die 226 Key Results aus
`Abrechnungsziffern.xlsx`.

| | |
|---|---|
| Modul-Strukturen mit Kürzel | **163** |
| davon im OKR-Katalog vorhanden | **137 (84 %)** ✅ |
| im Modul, aber **nicht** im Katalog | **26** ⚠ |
| im Katalog, nicht im Modul | 86 (überwiegend die SYSTEME-Gruppe) |

**Gute Nachricht:** Das Modul verwendet **bereits dieselben Kürzel**
(`OS-OCC`, `TMG`, `M-MAS`, `CRN` …). Die Schnittstelle ist damit im Kern ein
direkter Schlüsselabgleich — kein Mapping-Tabellenwerk nötig.

### ⚠ Die 26 Lücken — was das Modul markieren kann, der Katalog aber nicht kennt

Auffällig: Es sind fast durchweg **Strukturen, die diagnostisch relevant, aber
abrechnungstechnisch bisher nicht abgebildet sind.**

| Gruppe | Kürzel |
|---|---|
| **Nerven** | `N-MED` (Karpaltunnel) · `N-ULN` (Loge de Guyon) · `N-RAD` · `N-ISC` · `N-FEM` · `N-PER` · `N-TIB` (Tarsaltunnel) · `PLX` (Plexus brachialis) |
| **Bursae** | `BUR-SA` subacromialis · `BUR-TR` trochanterica · `BUR-K` prä-/infrapatellar |
| **Binde-/Stützgewebe** | `TND` Sehnen · `FAS` Faszien · `RET-F` Retinaculum flexorum · `LAB-H` Labrum/Kapsel · `BAK` Bakerzyste/Kapsel |
| **Kraniell/Dural** | `DUR` Dura/Membranen · `SIN` venöse Sinus |
| **Muskeln (Rotatorenmanschette)** | `M-SUP` Supraspinatus · `M-INF` Infraspinatus · `M-SUBS` Subscapularis · `MM-ERE-HWS` Erector HWS · `M-ECRL` |
| **Viszeral/urogenital** | `REC` Rektum · `LIG-U` Ligg. uterosacralia |

**Entscheidung nötig (Sondre / Abrechnung):** Sollen diese Strukturen in den
KEY-RESULT-Katalog aufgenommen werden? Sie sind klinisch führende Befunde
(Karpaltunnel, Supraspinatus-Tendinopathie, Bursitis) — ohne Katalogeintrag
lassen sie sich später nicht als Key Result übergeben.

### Die 86 „nur im Katalog"
Überwiegend die Gruppe **SYSTEME**: die 7 R (RLF, RNG, RHY, REG, REN, REL, RIS)
und die Organsysteme (BIO, POS, NEU, SEN, PSY, RES, CIR, DIG, URO, REP, END,
IMM, MET, CEL). Das ist **kein Fehler** — es sind Ziel- und Systemebenen, keine
anatomischen Einzelstrukturen.
**Ausnahme:** `POS-ANT` / `POS-POST` (Anterior-/Posteriortyp) erhebt das Modul
sehr wohl — unter `S.posture`. Diese Zuordnung ist bei der Verknüpfung
ausdrücklich herzustellen.

---

## 3. Übergabe-Format (Vorschlag für die Programmierer)

Aus dem gespeicherten Befund (`profiling_befund.daten`) lässt sich die Übergabe
ohne Zusatzeingabe ableiten:

```jsonc
{
  "patient_id": "…", "abteilung": "OST", "erstellt_am": "2026-08-04",
  "entscheidung": {                    // das rechte Dock, 1:1
    "behandeln": "frei",               // frei | nicht_ohne_abklaerung | offen
    "ziel": { "region": "schulter", "seite": "R", "struktur": "Sehne" },
    "intensitaet": "reduziert",        // voll | reduziert | keine_manipulation | stopp
    "gruende": ["Gefäßrisiko HWS"]
  },
  "key_result_kandidaten": [           // → Behandlungsplan-Modul
    { "kr": "M-SUP",  "name": "Supraspinatus", "seite": "R", "quelle": "ortho:Jobe", "befund": "auffällig" },
    { "kr": "OS-OCC", "name": "Os occipitale", "seite": "L", "quelle": "osteo:segment", "befund": "SD" }
  ],
  "systeme": ["POS-POST", "RES"],      // Haltungstyp & betroffene Systeme
  "icd10": ["M75.1"],
  "messwerte": [                       // → Ergebnisse-Modul (Ausgangswerte)
    { "test": "rom:schulter:Außenrotation", "seite": "L", "wert": 45, "einheit": "°", "norm": 60 }
  ]
}
```

**Regeln:**
- `kr` ist der **Schlüssel aus dem OKR-Katalog** — nur Kandidaten, keine Auswahl.
- Die Auswahl, Priorisierung und Technikzuordnung passiert im **Behandlungsplan-Modul**.
- Fehlt für eine markierte Struktur ein Katalog-Kürzel (s. die 26 Lücken), wird
  sie mit `kr: null` und Klartextnamen übergeben — sichtbar, aber nicht buchbar.

---

## 4. Was im Profiling vorbereitet ist
- Strukturkürzel **kompatibel** zum OKR-Katalog (84 %, gleiche Schlüssel)
- Befunde tragen **Herkunft** (wer, wann, welche Abteilung) → `PROV`
- ROM-Messwerte mit **Normwert und Seitendifferenz** → Ausgangswerte für den Verlauf
- Das Dock liefert **Entscheidung statt Befundliste** → direkt übergabefähig

## 5. Was die Programmierer bauen
Die eigentliche **Verknüpfung** zu Therapieplan- und Behandlungsplan-Modul.
Das Profiling stellt die Daten bereit — es ruft nichts auf und schreibt nichts
in die Folgemodule.
