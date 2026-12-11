# Übergabe — Lindebergs Profiling (für die Programmierer)

**Was das hier ist:** ein **interaktives Mockup**, kein Produkt. Eine einzelne
`index.html` ohne Login, ohne Backend-Anbindung, mit Demo-Daten. Zweck: der
klinische Inhalt, die Abläufe und das Design sind fertig durchdacht und
begehbar — ihr baut daraus das echte Modul in Lindebergs OS.

**Was ihr NICHT übernehmen müsst:** die App-Architektur. Kein Login, kein
State-Handling, kein Supabase-Client im Mockup — das habt ihr in eurem Stack
(Blazor) ohnehin sauberer. Das Mockup ist Referenz für *Inhalt + UX*, nicht für Code.

---

## 1. Im Repo

| | |
|---|---|
| `index.html` | das Mockup (Design + alle Tests/Abläufe, Demo-Daten inline) |
| `content/` | die 65 klinischen Datenbanken (Markdown) — Quelle der Katalog-Inhalte |
| `serve.py` | lokaler Server nur zum Anschauen (`python3 serve.py`) |

Zwei Stellen im Mockup sind die bewussten Platzhalter, die ihr durch echte Daten ersetzt:
- **`SESSION`** (oben im `<script>`) — Therapeut + Patient. Kommt bei euch aus der Anmeldung.
- **`ANAM`** — die Online-Anamnese des Patienten. Kommt bei euch aus der Anamnese-DB (s. u.).

---

## 2. Das Datenmodell — schon in Supabase angelegt (die eigentliche Spec)

Alles liegt in der **gemeinsamen** Supabase-DB mit dem Anamnese-Modul
(Projekt-Ref `fexkmpamofjmiysivzzy`). Ein Patient, eine Akte, beide Module
hängen dran. Das leere Projekt `czaszqpnxwgdoakihmis` wird nicht gebraucht (kann weg).

### `patients` — die Akte (Rückgrat)
| Spalte | Typ | Hinweis |
|---|---|---|
| `id` | uuid PK | eigene ID der Akte |
| `auth_user_id` | uuid, unique, → `auth.users`, nullable | Login-Verknüpfung; NULL = Laufkundschaft ohne Konto |
| `vorname`, `nachname`, `geburtsdatum`, `notiz` | | Stammdaten |
| `erstellt_von` | uuid → `auth.users` | welcher Therapeut angelegt hat |
| `created_at`, `aktualisiert_am` | timestamptz | Trigger pflegt `aktualisiert_am` |

### `profiling_befund` — versioniert je Patient / Abteilung / Zeitpunkt
| Spalte | Typ | Hinweis |
|---|---|---|
| `id` | uuid PK | |
| `patient_id` | uuid → `patients` (ON DELETE CASCADE) | |
| `abteilung` | text, CHECK in (`OST`,`PHY`,`TRA`,`VM`) | **Kern der Versionierung** |
| `daten` | jsonb | der komplette Befund-Zustand (im Mockup das Objekt `S`) |
| `app_version`, `katalog_version` | text | welcher Inhaltsstand zugrunde lag |
| `status` | text, CHECK in (`entwurf`,`abgeschlossen`) | |
| `therapeut_id` | uuid → `auth.users` | |
| `erstellt_am`, `aktualisiert_am` | timestamptz | Index auf `(patient_id, abteilung, erstellt_am desc)` |

**Versionierungs-Prinzip:** *nicht* eine Zeile pro Patient, sondern eine pro
Untersuchung. Ein Patient hat beliebig viele Befunde über die Jahre, getrennt
je Abteilung. „Letztes Jahr OST, dieses Jahr wieder" = neue Zeile.

### `profiling_katalog_versionen` — der versionierte Inhalt (analog `regelwerk_versionen` der Anamnese)
`version` (PK) · `hash` · `abteilung` · `daten` jsonb · `beschreibung` · `veroeffentlicht_am`.
Hier werden später die `content/`-Datenbanken als seedbare Katalog-Version abgelegt (noch offen).

### RLS (Row Level Security)
- **`patients` / `profiling_befund`:** Therapeut/Admin haben Vollzugriff; ein
  Patient sieht nur die eigene Akte / eigene Befunde.
- Der Rollen-Check läuft über `private.ist_therapeut()` (SECURITY DEFINER,
  liest `public.profiles.rolle` ∈ {`therapeut`,`admin`}). Bewusst im Schema
  `private`, damit nicht über die REST-API aufrufbar.
- **`anamnese_stand`** (Tabelle des Anamnese-Moduls) hat zusätzlich eine
  Therapeuten-Leseregel bekommen, damit das Profiling die Anamnese eines
  Patienten lesen kann.

### Anamnese → Profiling (die Verbindung)
Der Patient füllt die Anamnese aus (`anamnese_stand`, keyed by `auth.users.id`).
Das Profiling liest sie über `patients.auth_user_id → anamnese_stand.user_id`.
Im Mockup ist das das `ANAM`-Objekt; die Demo zeigt die Struktur unter
`anamnese_stand.daten.lindebergs_anamnese_v1.profiling` (Beispiel: Patient
„Max Mustermann", inkl. Red Flag „Blutverdünner").

---

## 3. Was ihr baut
Das echte Modul in Lindebergs OS: Anmeldung, Rechte, Persistenz, Anbindung an
die o. g. Tabellen — professionell in eurem Stack. Der klinische Inhalt und die
Abläufe sind hier fertig; das Datenmodell steht in Supabase. Fragen zum
klinischen Teil klärt ihr mit Sondre.

---

## 4. Test-Katalog — die pflegbare Test-Datenbank

Ziel: Tests **hinzufügen, entfernen und umsortieren, ohne Code anzufassen**.

### Tabelle `profiling_tests` (in Supabase angelegt)
| Feld | Zweck |
|---|---|
| `schluessel` (unique) | stabiler Code, z. B. `goa:rl-psoas`, `ortho:schulter:Jobe / Empty-Can` |
| `name` | Anzeigename |
| `kategorie` | safety · ortho · neuro · typologie · systemcheck · osteo_routine · viszeral · kraniell · kiefer · paediatrie · gynuro · training · vitalmedizin |
| `abteilung` | BASIS · PHY · OST · TRA · VM |
| `region` | schulter, hws, leber … |
| `gruppe` | Phase/Untergruppe (z. B. „Muskel/Sehne", „Stehen", „Red Flags") |
| **`position`** | **Reihenfolge im Workflow** |
| `ausgangslage` · `ausfuehrung` · `worauf_achten` | „wie geht der Test?" |
| `optionen` (jsonb) | Antwortmöglichkeiten (Chips) |
| `seiten` | L/R relevant? |
| `einheit` · `normwert` · `norm_hinweis` | ROM-Referenzwerte (Neutral-Null) |
| `evidenz` (A/B/C) · `icd10` · `quelle` | Einordnung, Autorität |
| `kern` | Kerntest (immer) vs. optional |
| `indikation` | wann ist der Test indiziert (Andockstelle für die KI-Empfehlung) |
| `video_url` | Video je Test (geplant) |
| **`aktiv`** | **ausschalten ohne löschen** |

**RLS:** lesen = jeder Angemeldete · schreiben = nur `rolle='admin'`.
Die Admin-Oberfläche (Tests pflegen) baut ihr — die Tabelle ist dafür ausgelegt.

### Datenbestand
- **`tests_export.json`** — alle **232 Tests** aus dem Mockup, maschinenlesbar
  (150 mit Ausführungstext, 51 mit ROM-Normwert).
- **`seed_tests.sql`** — dieselben 232 Tests als fertiges INSERT-Skript.
  Im Supabase SQL-Editor ausführen (nach der Migration `profiling_test_katalog`);
  `on conflict (schluessel) do nothing`, also gefahrlos wiederholbar.
- In der DB liegt bereits eine **Auswahl über alle 8 Kategorien** als Funktionsnachweis.

**Aufteilung:** safety 30 · ortho 117 (inkl. 51 ROM-Messgrößen) · osteo_routine 29 ·
viszeral 9 · kraniell 11 · kiefer 10 · paediatrie 16 · gynuro 10.

---

## 5. Modulgrenze & Schnittstelle zu den Folgemodulen

**Das Profiling ist rein diagnostisch.** Therapieplan und Behandlungsplan sind
**eigene, bereits bestehende Module** — sie werden später nur **verknüpft**.
Im Profiling wird kein Behandlungsplan definiert und keine Technik gewählt.

**Anschlussfähig ist es bereits:** Der Strukturkatalog des Moduls nutzt dieselben
Kürzel wie der hausinterne **KEY-RESULT-Katalog** (`Lindebergs OS/Abrechnungsziffern.xlsx`)
— **84 % Deckung** (137 von 163 Kürzeln, u. a. `OS-OCC`, `TMG`, `M-MAS`).
Die Übergabe ist damit ein direkter Schlüsselabgleich, kein Mapping-Werk.

Vollständige Spezifikation inkl. Übergabe-JSON und der 26 offenen Katalog-Lücken:
**`content/18_Schnittstelle_Profiling_zu_Folgemodulen.md`**,
Katalog maschinenlesbar in **`okr_katalog.json`**.

---

# ⚠ Die Architekturentscheidung: Befunde an Strukturen, nicht Ergebnisse an Tests

> **Das ist der wichtigste Abschnitt dieses Dokuments.** Er entscheidet über das
> Datenmodell, und ein späterer Wechsel wäre ein Umbau, kein Patch.

## Die Frage

Ein Befund kann auf zwei Arten gespeichert werden:

```jsonc
// A — test-zentriert
{ "test_id": "st-vorlauf", "ergebnis": "positiv rechts" }

// B — struktur-zentriert
{ "struktur": "ilium", "seite": "rechts", "befund": "SD",
  "quelle": ["st-vorlauf", "si-vorlauf", "bl-sakrum"] }
```

**B ist richtig.** Begründung aus der Praxis (Sondre, 11.12.2026):

> „Ein ISG-Test ist ja nur ein Prozess von vielen, vielen Tests, die irgendwie
> zu einem Ergebnis führen. Deswegen ist zum Beispiel der Vorlauftest positiv
> rechts unwichtig zu dokumentieren."

Dasselbe sagt die Dokumentationsregel des Advisory Boards aus medizinisch-
rechtlicher Sicht (→ `BOARD-BEFUND-2026-08.md`, Abschnitt 2):

> **Sicherheit = Block + jedes Positiv · Behandlung = Struktur, nicht Test ·
> Messung = Zahl · Alles andere = Schlussfolgerung.**

Und § 630f Abs. 2 BGB verlangt nur die *„aus fachlicher Sicht wesentlichen"*
Maßnahmen und **deren Ergebnisse** — nicht jeden Handgriff dorthin.

## Die Zielvorstellung: drei Avatare

Sondres Entwurf (11.12.2026, ausdrücklich als Idee, nicht als fertige Spec):

| Ebene | Was dort markiert wird |
|---|---|
| **Skelett** | Gelenke und Segmente: „3. Rippe hinten links", „BWK 3/4", „Sakrum rechts" |
| **Muskeln & Faszien** | myofasziale Befunde |
| **Organe** | viszerale Befunde |

Der Befund ist das, was auf dem Avatar steht. Die Tests sind der Weg dorthin —
sie erzeugen den Befund, werden aber nicht einzeln zur Akte.

## Was davon schon existiert

Das Mockup hat **zwei der drei Ebenen** bereits implementiert:

```js
S.mapLayer = 'skelett' | 'myo'          // Umschalter in der Körperkarte
S.map['shL|M. supraspinatus'] = {t:'m'} // Struktur → Befund, t = s|m
PROV['map|shL|M. supraspinatus']        // wer, wann, welche Abteilung
```

`S.map` ist bereits **struktur-zentriert**: Schlüssel ist `siteId|Struktur`,
nicht `testId`. Die Herkunft hängt getrennt daran (`PROV`).

**Was fehlt:** der Organ-Layer, und die Verknüpfung „welche Tests haben zu
diesem Befund geführt".

## Was das für die Umsetzung heißt

1. **`profiling_befund.daten` nach Strukturen gliedern, nicht nach Tests.**
   Die Tests gehören als `quelle`-Array an den Befund, damit nachvollziehbar
   bleibt, woraus er entstand — aber die Abfrage „welche Strukturen sind
   betroffen" darf nicht über eine Testtabelle laufen müssen.
2. **Die Strukturschlüssel existieren schon** und sind mit dem OKR-Katalog
   kompatibel (84 %, gleiche Kürzel: `OS-OCC`, `TMG`, `M-MAS` …) →
   `content/18_Schnittstelle_Profiling_zu_Folgemodulen.md`. Damit wird aus
   einem markierten Befund ohne Zwischenschritt ein Key-Result-Kandidat.
3. **Ausnahmen, die test-zentriert bleiben müssen:**
   - **Safety** — dort ist der Nachweis *„dieser Block wurde geprüft"* selbst
     der dokumentationspflichtige Inhalt (§ 630h Abs. 3 BGB).
   - **Messwerte** — ROM in Grad, Kraft in Newton: Zahl, Einheit, Datum,
     Untersucher. Sie hängen am Test, nicht an der Struktur.
   - **Provokationscluster** — dort ist der *Trefferstand* der Befund
     („ISG rechts · 3/4 positiv"), nicht die Einzeltests. Siehe Laslett 2005.

## Status

**Idee, nicht entschieden.** Sondre hat sie am 11.12.2026 eingebracht und
ausdrücklich als noch nicht durchdacht bezeichnet. Vor der Umsetzung ist sie
zu diskutieren — aber das Datenmodell sollte **jetzt schon so angelegt werden,
dass es struktur-zentriert funktioniert**, weil ein späterer Wechsel teuer ist.

---

# Architektur-Panel 11.12.2026 — verifizierte Befunde

> Zwei Panels haben Datenmodell und Interaktion geprüft. Unten steht nur, was
> **am Code bzw. an der Datenbank nachgeprüft** ist. Was die Panels empfohlen,
> ich aber nicht verifizieren konnte, ist als Vorschlag gekennzeichnet.

## ⚠ Fallstricke, die beim Bauen sofort zuschlagen

**1. `kr` allein ist KEIN eindeutiger Schlüssel.** Im OKR-Katalog (226 Einträge)
sind drei Kürzel doppelt belegt — eines davon kollidiert semantisch:

| Kürzel | Bedeutung 1 | Bedeutung 2 |
|---|---|---|
| **`M-PEC`** | **M. Pectoralis major** (THORAX) | **M. Pectineus** (HÜFTE-OBERSCHENKEL) |
| `M-LEV` | M. Levator scapulae (HALS) | derselbe Muskel (THORAX) — harmlos |
| `THI` | Thoracic Inlet (THORAX) | Thoracic Inlet funktionell (SCHULTERGÜRTEL) |

→ **Primärschlüssel ist `(region, kr)`**, geprüft eindeutig über alle 226.
Wer `kr` allein nimmt, verwechselt Brustmuskel und Leistenmuskel.

**2. Schreibweise: `TH`, nicht `T`** — am 11.12.2026 vereinheitlicht.
Das Mockup schrieb `T1`–`T12`, der Katalog `TH1`–`TH12`. Die Hausterminologie
ist **TH** (Sondre: „wir nutzen TH3, TH4, L3, L4, C4, C5"). 114 Kürzel und 414
Fließtextstellen umgestellt, in `index.html` und `routine.html`.

**3. Granularität: beide Entitäten sind gültig, und das ist kein Fehler.**
`BODY.segs` führt **einzelne Wirbel** (`TH4`), der OKR-Katalog **Gelenkpaare**
(`TH3-TH4`). Beides wird klinisch gebraucht, weil es zwei verschiedene Befunde
sind:

| Befund | Sitzt am | Beispiel |
|---|---|---|
| Druckdolenz, Gewebetextur, Rippenbefund | **Wirbel** | `TH5` druckdolent · `R3 links` |
| Bewegungsrestriktion, somatische Dysfunktion | **Gelenkpaar** | `TH4-TH5` restriktiv |
| Gruppendysfunktion | **Spanne** | `TH3–TH6` |

Empfehlung: **alle drei als eigene Einträge in `profiling_struktur` führen**,
unterschieden über `eltern_kr` und ein Feld `granularitaet`
(`wirbel` | `segment` | `spanne`). Der Katalog hat die Segmente bereits;
Einzelwirbel und Rippen sind dort als `R1`–`R12` teils vorhanden, für die
Wirbel zu ergänzen.

Für die **OKR-Übergabe** gilt: Ein Befund am Einzelwirbel ohne Segmentangabe
schlägt die beiden angrenzenden Segmente als Key-Result-Kandidaten vor, statt
willkürlich eines zu wählen. Der Therapeut entscheidet im Behandlungsplan.

**4. Zwei Schlüsselformate für dasselbe.** `S.map` speichert deutsche
Anzeigenamen (`bws|T5|L`), `S.osb.wt.list` speichert OKR-Kürzel
(`SCHULTER|M-SUP`). Ein Join über den Namen scheitert: `BODY.muscles.hws` sagt
„Suboccipitale", der Katalog „MM. Subokzipital (Gruppe)". **Vor allem anderen
auf ein Format bringen.**

**5. Das Mockup ist unvollständiger als der Katalog, nicht umgekehrt.** `STRUKTUR`
in `index.html` lässt `C4-C5`, `C5-C6`, `L3-L4` aus und hat gar keine
BWS-Segmentpaare und keine Einzelrippen; `okr_katalog.json` hat sie alle.
→ **Nicht `STRUKTUR` als Quelle nehmen, sondern `okr_katalog.json`.**

## Die größte inhaltliche Lücke: „geprüft und o. B." fehlt

`S.map` speichert **nur Positive** („Markieren (nur Dysfunktionen)"). Damit ist
**nicht unterscheidbar, ob eine Struktur unauffällig war oder gar nicht
untersucht wurde** — und folglich lässt sich Uneinigkeit zwischen Abteilungen
grundsätzlich nicht anzeigen. Der interessante Fall („OST markiert ISG rechts,
PHY hat dieselbe Region untersucht und nichts gefunden") ist im heutigen
Modell unsichtbar.

Die Lösung existiert im Haus bereits: Safety arbeitet mit **Block + Ergebnis,
auch o. B.** Dasselbe auf Regionsebene — ein Datensatz je geprüfter Region und
Sitzung, Befundliste darf leer sein. Kosten: ein Klick je Region. Nutzen:
Konsens und Dissens werden überhaupt erst berechenbar.

## Zwei Dimensionen, die man NICHT abfragen muss

**`quelle` (welcher Test führte zum Befund)** ist ableitbar: `S.step` und
`S.track` sagen, in welchem Schritt der Therapeut steht. `toggleMark` wirft das
heute weg. **Ein Feld mehr beim Schreiben, null Klicks mehr.**

**`chronisch`** ist keine Befundart, sondern eine Zeitachse — ableitbar aus der
Befundreihe (`S.osbHist`): Was in der Vorsitzung schon stand, *ist* chronisch.
Alternativ gehört es an die Episode (`S.stage`), nicht an die Struktur.

## Zwei Konsistenzbrüche im Bestand

- **`befundeGesamt()`** (Dock-Figur und Lastbalken) sammelt `S.map`, `S.marks`
  und `S.sat` — **aber nicht `S.osb`**. Die Segmentbefunde der Osteo-Routine
  und die ganze Weichteilliste erscheinen deshalb nicht in der Figur.
- **`S.map['bws|T5|L']` und `S.osb.bws.seg['T5']` erfassen dasselbe** in zwei
  Formaten mit zwei Deskriptorensätzen. Bei vier Abteilungen an einem Patienten
  wird daraus ein Widerspruch in der Akte.

## Eine technische Grenze, die jede Gestensteuerung blockiert

`renderMainInner()` setzt `m.innerHTML = view…()`, und jeder `toggleSeg` ruft
`renderMain()`. **Damit wird das Element unter dem Finger mitten in der Geste
zerstört** — Ziehen oder Halten ist unmöglich. Wer Gesten am Avatar will, muss
die Attribute direkt patchen (`el.dataset`) und `renderMain()` erst beim
`pointerup` aufrufen.

## Vorschläge der Panels — nicht verifiziert, zur Prüfung

- **Avatar als Kontrollbild statt als Eingabe.** Begründung: Das Diktat ist
  bereits schneller (ein Satz → drei Rippenmarken mit Seite), und `siteClick`
  öffnet ohnehin eine Strukturliste statt direkt zu markieren. Der Avatar
  zeigt dann, was verstanden wurde.
- **Abteilung als Ringposition statt als Farbe** (12 Uhr OST, 3 PHY, 6 TRA,
  9 VM), Ring erscheint erst ab zwei Abteilungen — dann *ist* der Ring die
  Konvergenzmarke.
- **Vorgeschichte: rund = heute, eckig = Geschichte**, hinter dem Umriss
  gezeichnet, `pointer-events:none`, nie in Warnfarbe, nie im Zähler
  mitgezählt. Eigene Tabelle mit `dauerhaft` (altert nie) und `konsequenz`
  (Technikverbot) — ohne das zweite Feld ist der Layer Dekoration.
- **Layer als Spalte, nicht als Datendimension.** Sonst folgt bei jeder neuen
  Strukturart (Nerven, Bursae, Dura) ein neuer Layer statt eines Enum-Werts.

## Was am Avatar grundsätzlich nicht geht

Vorne/hinten (eine frontale Figur; „3. Rippe hinten" ist nicht
darstellbar) · Suturen (20+ auf einem 18-px-Kreis) · Tiefe (Niere, QL und L2
teilen eine Bildkoordinate) · ortlose Befunde: Zink-Muster, Listening,
Beinlängendifferenz, Atemtyp, ROM in Grad, Vitalmedizin · Zeitverlauf.
→ Diese gehören in Raster und Listen, die großenteils schon existieren.

## Datenbankstand — geprüft am 11.12.2026

| Tabelle | Zeilen |
|---|---|
| `profiling_tests` | **12**, verteilt über **alle 8 Kategorien** — wie im Handoff beschrieben |
| `profiling_befund` | 5 |
| `patients` | 1 |
| `profiling_katalog_versionen` | **0 — echte Lücke**, hier fehlt der Katalogstand |

*(Ein Panel meldete alle Tabellen als leer. Das war falsch und ist hiermit
korrigiert — vermutlich während einer Auto-Pause des Projekts geprüft.)*
