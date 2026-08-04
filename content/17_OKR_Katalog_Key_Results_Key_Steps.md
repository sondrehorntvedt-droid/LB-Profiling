# OKR-Katalog — Key Results & Key Steps (die bestehende Hausdatenbank)

> **Quelle:** `Lindebergs OS/Abrechnungsziffern.xlsx` — 21 Blätter, darunter
> **KEY-RESULT**, **KEY-STEP**, ICD-10 DIAGNOSEN, HP-ZIFFERN, VM, TRA-PROFILING,
> BLANKO-VERORDNUNG, Preise. **Diese Datenbank existiert bereits und ist im
> Abrechnungsmodul im Einsatz — sie wird nicht neu erfunden, sondern angebunden.**
> Maschinenlesbar extrahiert nach `okr_katalog.json` (im App-Repo).

---

## 1. Warum das für das Profiling zentral ist

Aus dem Profiling entsteht der Behandlungsplan (→ `16_Vom_Profiling_zum_Behandlungsplan.md`):

| OKR-Ebene | Inhalt | Woher |
|---|---|---|
| **Objective** | das Ziel | Anamnese |
| **Key Result** | Struktur · Region · System | **← wird im Profiling markiert** |
| **Key Step** | Technik | Behandlungsplan / Doku-Modul |

Die **Key Results sind genau die Strukturen, die das Profiling als auffällig
markiert.** Deshalb muss der Strukturkatalog des Moduls mit diesem Katalog
zusammenpassen — sonst bricht die Kette zwischen Diagnostik und Abrechnung.

---

## 2. Key Results — 226 Einträge, 12 Gruppen

Aufbau je Zeile: **Region · Struktur/System · KR-Kürzel · Bedeutung · Abrechnung**

| Gruppe | Anzahl |
|---|---|
| **SYSTEME** (s. u.) | 23 |
| KOPF | 22 |
| HALS | 19 |
| **THORAX** | 45 |
| SCHULTERGÜRTEL–OBERARM | 16 |
| ELLENBOGEN–UNTERARM | 11 |
| HAND | 8 |
| RUMPF | 20 |
| BECKEN | 16 |
| HÜFTE–OBERSCHENKEL | 14 |
| KNIE | 6 |
| UNTERSCHENKEL–FUSS | 26 |

### Die Gruppe SYSTEME — beginnt mit den 7 Faktoren

⚠ **Nicht verwechseln (Korrektur):** Diese sieben sind die **7 Faktoren für
Gesundheit & Vitalität** (Fossum/Lindebergs) — **nicht** die „7 R des Trainings"
(Release, Reset, Reprogram …), die ein eigenes System der Trainingsabteilung sind.
Die 7 Faktoren werden in der **Anamnese** als Selbsteinschätzung erhoben
(`A04_sieben_faktoren.js`, VAS 0–10 je Faktor) und stehen hier **an erster Stelle**
des Key-Result-Katalogs:

**Maßgeblich ist die Definition im Katalog** (fachlich, breiter) — die Anamnese
formuliert dieselben Faktoren patientennah für die Selbsteinschätzung.

| KR | Faktor (Katalog-Definition) | Was dazugehört | Patientenfrage (Anamnese) |
|---|---|---|---|
| **RLF** | Relief — Schmerzfreiheit / Entlastung | Reduktion von Schmerz, Druck, Entzündung, funktioneller Überlastung | Wohlbefinden & Schmerzfreiheit |
| **RNG** | **Range — Mobilität / Stabilität / Kraft / Ausdauer** | Beweglichkeit, **Gelenkstabilität, muskuläre Kraft und funktionelle Belastbarkeit** | Beweglichkeit & Bewegungsfreiheit |
| **RHY** | Rhythm — Schlaf / Wach / Zyklus / vegetative Rhythmen | Chronobiologie, Schlafqualität, hormonelle Zyklen, Cranio-Rhythmus | Lebensrhythmus & Erholung |
| **REG** | Regulation — Stress / ANS / Homöostase | Autonome Balance, Stressverarbeitung, Homöostase/Allostase, Immunsystem | Selbstregulation & Gleichgewicht |
| **REN** | Re-Energize — Energie / Erholung / Mitochondrien | Zellenergie, mitochondriale Funktion, Regenerationsfähigkeit | Energie & Vitalität |
| **REL** | Relations — Verbundenheit / Bedeutung / Umfeld | Soziale Einbindung, emotionale Stabilität, Sinnhaftigkeit | Soziale Verbindungen |
| **RIS** | Rise — Lernen / Wachstum / Resilienz | Anpassungsfähigkeit, persönliche Entwicklung, Resilienz | Lebenssinn, Motivation & Wachstum |

> ⚠ **RANGE ist mehr als Beweglichkeit** (Sondre, 04.08.2026): Der Faktor umfasst
> **Mobilität, Stabilität, Kraft und Ausdauer** — ggf. auch Schnelligkeit.
> Das ist der Faktor, an dem die **Trainingsabteilung** primär arbeitet; die
> Beweglichkeit allein (ROM) ist nur sein sichtbarster Teil. Für die Zuordnung
> Befund → Faktor heißt das: ROM-Messwerte, **Kraftmessungen (Griffkraft, Vald/
> Biodex), Ausdauer (Spiro-Ergo) und Stabilitätstests zahlen alle auf RNG ein.**

Danach die Organ-/Funktionssysteme: **BIO** biomechanisch · **POS** postural
(inkl. **POS-ANT** Anteriorer/Inspirationstyp und **POS-POST** Posteriorer/
Exspirationstyp) · **NEU** neurologisch · **SEN** sensorisch · **PSY**
psychosozial · **RES** respiratorisch · **CIR** zirkulatorisch · **DIG**
Verdauung · **URO** urogenital · **REP** Reproduktion · **END** endokrin ·
**IMM** immunologisch · **MET** metabolisch · **CEL** zellulär.

> **Wichtig:** Die Systeme sind **abteilungsübergreifend**. Ein Key Result kann
> ein Knochen sein (OS-OCC Os occipitale), ein Muskel (M-MAS Masseter), ein
> Gelenk (TMG Kiefergelenk) — **oder ein Organsystem** (DIG, END), das die
> Vitalmedizin behandelt. Dieselbe Logik, andere Abteilung.

---

## 3. Key Steps — 72 Techniken

Aufbau je Zeile: **Region/Struktur · KS-Kürzel · Technik · Abrechnungsziffer · KR-Scope**

Beispiele: **HVLA** (High Velocity Low Amplitude Thrust) · **MOB** Mobilisation
translatorisch · **GLI** translatorisches Gleiten · **MET** · **MFR** ·
**BLT** · **CRN** kraniell · **FDM** · **GOT** · **CUP** Cupping · **MIC**
Mikrostrom · **IHHT** · **MAG** Magnetfeld · **INF** Infusion · **AKU** …

**Der entscheidende Teil ist die Abrechnungsverknüpfung:** Jeder Key Step trägt
die passenden Ziffern **mit Geltungsbereich** — z. B. HVLA → *34.1
Chiropraktische Behandlung (alle Gelenke)* · *35.2 Osteopathische Behandlung
(Schulter, ISG)* · *20.1 Atemtherapie (BWS, Rippen, Sternum, Clavicula,
Thoracic Inlet)*. Die Technikwahl bestimmt also unmittelbar die Abrechnung.

### Vitalmedizin
Eigenes Blatt **VM**: Key-Step / Gerät / Anwendung · Dauer · aktiv/passiv ·
Kern-Ziffer · Preis · Ergänzungsziffern. Enthalten u. a. Photobiomodulation
(PBM/Infrarot), Mikrostrom, Hydro-Wasserstoff, IHHT, Magnetfeld,
TENS/Reizstrom/Ultraschall, Vacon.

---

## 4. ⚠ Lücke: Training (TRA)

**Für die Trainingsabteilung gibt es noch keine Key Results / Key Steps.**
Das Blatt `TRA-PROFILING` enthält nur die **Abrechnungsziffern** für die
Diagnostik (Bewegungsprofiling 60 Min, Spiro-Ergo, Scaneca, Kraft-Test, Multiscan).

**Was ergänzt werden muss** (Sondre, 04.08.2026):
- **Key Results Training** = Regionen, die gestärkt · stabilisiert · gedehnt werden sollen
- **Key Steps Training** = konkrete **Trainingsübungen** mit **Gewicht,
  Wiederholungen, Sätzen**
- Steuergröße: **welche der 7-R-Trainingsphasen** — daraus folgt, welche Übungen
  mit welcher Dosierung

---

## 5. Konsequenz fürs Profiling-Modul

1. **Strukturkatalog abgleichen:** Was das Modul als somatische Dysfunktion
   markieren kann, sollte auf die 226 Key Results abbildbar sein (Kürzel als
   Schlüssel, z. B. `OS-OCC`, `TMG`, `M-MAS`).
2. **Systeme nicht vergessen:** Nicht nur Knochen/Muskeln — auch DIG, END, RES
   usw. sind gültige Key Results (Vitalmedizin, viszerale Osteopathie).
3. **Übergabe vorbereiten:** Am Ende des Profilings stehen die markierten
   Strukturen als **Kandidaten für Key Results** bereit — auswählbar, ergänzbar,
   ablehnbar. Die Technikwahl (Key Step) passiert **nicht** hier, sondern im
   Behandlungs-/Doku-Modul.
