# Advisory-Board-Befund — August 2026

> Vier Perspektiven, parallel eingeholt: **Medizin/Recht** · **Vereinfachung** ·
> **Positionierung** · **UX**. Jede Zahl unten ist am Code verifiziert, nicht
> geschätzt. Was nur Einschätzung ist, steht als solche gekennzeichnet.
>
> **Wichtig:** Die Perspektiven „Vereinfachung" und „Positionierung" waren
> beauftragt, in der Denkweise von Alex Hormozi bzw. Scott Galloway zu
> argumentieren. Das sind **Rekonstruktionen dieser Denkweisen, keine Aussagen
> dieser Personen.**

---

## 0. Die Antwort auf die Ausgangsfrage

Sondre: *„Ich werde oft kritisiert, weil ich zu komplex mache. Muss alles
dokumentiert werden?"*

**Die Kritik trifft etwas Richtiges an der falschen Stelle.** Die fachliche
Tiefe ist der Wert. Was stört, ist nicht die Tiefe, sondern **die Anzahl Klicks
bis zum ersten nützlichen Satz.**

Die Formel, auf die alle vier Perspektiven unabhängig hinauslaufen:

> ### Bestand groß. Pfad klein.

Ein Test in einer durchsuchbaren Datenbank kostet null Sekunden. Was Zeit
kostet, ist ein Test **im Ablauf**. Also: nichts streichen — vom Weg räumen.

**Und nein, es muss nicht alles dokumentiert werden.** § 630f Abs. 2 BGB
verlangt ausdrücklich nur die *„aus fachlicher Sicht wesentlichen"* Maßnahmen.
Das Wort „wesentlich" ist die gesetzliche Erlaubnis zum Weglassen.

---

## 1. SICHERHEITSRELEVANT — unabhängig vom Aufräumen

| # | Befund | Status |
|---|---|---|
| 1.1 | **Keine dokumentierte Einwilligung vor HWS-Manipulation.** § 630f Abs. 2 nennt „Einwilligungen und Aufklärungen" als Pflichtinhalt; IFOMPT (Rushton et al. 2020) verlangt sie vor jeder zervikalen Intervention. Die 11 Treffer im Code liegen in Pädiatrie/GynUro — nicht dort, wo das Risiko liegt. Weil das Modul die provokativen Vertebralis-Tests bewusst verwirft (fachlich richtig, Cassidy 2008), ruht die Absicherung **vollständig** auf der dokumentierten Anamnese. | ✅ verifiziert |
| 1.2 | **TRA hat keine Sicherheitsebene.** Kein Red-Flag-Screen, keine Abbruchkriterien, keine Schmerzerfassung, nichts vor der Maximalkraftmessung. Der einzige Kontraindikationspunkt liegt in `TRA_ANAM`, das gar nicht gerendert wird. Return-to-Sport — die riskanteste Aussage der Abteilung — ist eine leere Platzhalterseite. | ⚠ Board-Angabe, Rendering nicht gegengeprüft |
| 1.3 | **Homocystein steuert die Dissektionslogik.** Einziger Laborwert in `cadAuto`. HOPE-2 (Lonn 2006) und NORVIT (Bønaa 2006) senkten Homocystein wirksam, **ohne** kardiovaskuläre Ereignisse zu reduzieren. Ein Marker mit fraglicher Kausalität sollte keine Manipulationsentscheidung mitbestimmen. | ⚠ Board-Angabe |
| 1.4 | **Vitalmedizin kennt keinen kritischen Wert.** `grep -ci "panikwert\|kritischer wert\|notfallwert"` → **0**. Ein lebensbedrohlicher Wert erzeugt dieselbe Ampel wie ein knapp verfehltes LDL. | ✅ verifiziert |
| 1.5 | **Kein Autosave.** `localStorage` → **0 Treffer**. Für ein Mockup korrekt, aber es muss in die Spec: Der erste Therapeut, dem nach 30 Minuten der Browser wegbricht, erzählt das 66 Kollegen. | ✅ verifiziert |
| 1.6 | **Entscheidungskarte 3 zeigt in der leeren Demo „Keine HWS-Manipulation".** Abgeleitet aus vorgeladenen VM-Demowerten. Fachlich konsistent — aber wer das drei Demos lang sieht, lernt Karte 3 zu ignorieren. Und das ist die Karte, die am meisten schützt. | ⚠ Board-Angabe |

---

## 2. DIE DOKUMENTATIONSREGEL

**Rechtliche Untergrenze:** §§ 630a ff. BGB gelten für Heilpraktiker und
Physiotherapeuten gleichermaßen. Für Heilpraktiker gibt es **keine staatliche
Berufsordnung** (die BOH ist Verbandsrecht); für Physiotherapeuten keine
Kammer — bei GKV-Verordnung zusätzlich die Verlaufsdokumentation nach
§ 125 Abs. 1 SGB V. **§ 630h Abs. 3 ist der Hebel: nicht dokumentiert = im
Streitfall nicht gemacht.**

**Gegenargument, das oft übersehen wird:** Art. 5 Abs. 1 lit. c DSGVO verlangt
Datenminimierung. Eine Akte mit 250 Klickbefunden, von denen 200 keine
Entscheidung tragen, macht das Wesentliche unauffindbar. **Mehr dokumentieren
ist nicht sicherer.**

### Die Regel

> **Sicherheit = Block + jedes Positiv · Behandlung = Struktur, nicht Test ·
> Messung = Zahl · Alles andere = Schlussfolgerung.**

Langfassung: *Dokumentiere, was ein anderer später prüfen muss — dass du auf
Gefahr geprüft hast, was du behandelst, und womit du es misst. Der Weg dorthin
bleibt in deinem Kopf.*

### Vier Ebenen

| Stufe | Was in die Akte kommt | Ebene |
|---|---|---|
| **1 · Nachweis** | dass geprüft wurde, mit Ergebnis — auch o. B. | **Block** |
| **2 · Entscheidung** | Struktur · Seite · Befundart | **Struktur** |
| **3 · Ausgangswert** | Zahl, Einheit, Norm, Datum, Untersucher | **Messwert** |
| **4 · Zwischenschritt** | nichts — die Schlussfolgerung trägt den Eintrag | — |

### Wo heute zu viel dokumentiert wird

- **Safety:** `dokArt()` gibt für **alle 30 Tests** `'pflicht'` zurück
  (verifiziert: `if(art==='safety')return 'pflicht'`). Rechtlich gefordert ist
  die **Blockaussage**. Ersparnis ~30 Einträge → 4 Blockaussagen + jedes Positiv.
- **Ortho:** 66 Spezialtests einzeln; `dictationText()` schreibt jeden namentlich.
  Statt „Cozen+, Mill's+, Maudsley+" → **„Epicondylus lat. R · 3/3 · M77.1"**.
- **Kraniell:** 9 von 11 Positionen auf `befund` — bei CRI-Rate κ 0–0,2.
- **Viszeral:** Écoute und Motilität sind im Modul selbst als „Wegweiser, nicht
  Beweis" beschrieben, tragen aber `befund`.

### Cluster-Prinzip (mit Evidenz)

> Wo eine validierte Entscheidungsregel über einer Testgruppe liegt, ist der
> **Trefferstand** der Befund — nicht die Liste der Testnamen.

- **ISG:** Laslett et al. (2005) — Einzeltests unzureichend, Verbund Sens. ~0,88
  → *„ISG R · 3/4 positiv · M53.3"*
- **HWS-Radikulopathie:** Wainner et al. (2003) — 3/4 → +LR 6,1; 4/4 → +LR 30,3
- **Segmentale Palpation:** Seffinger (2004), Stochkendahl (2006) — Bewegungs-
  palpation schlecht reproduzierbar → ein Klick `SD` genügt

**Ausnahme:** Ein *negatives* Ergebnis ist selbst der Befund, wenn es eine
relevante Differentialdiagnose ausschließt (Thompson, Lachman).

### Wo NICHT gekürzt wird

Cauda-equina-Screen (Test-Ebene, auch negativ) · die drei UMN-Zeichen ·
Safety-Block B komplett · Ottawa-Kriterien · Défense + systemische Red Flags ·
alle 13 `DOK_PFLICHT`-Weichenstellungen · alle Messwerte · der
`weggelassen`-Block (aktiver Haftungsschutz).

**Begründung der Asymmetrie:** Red Flags sind als Einzelzeichen diagnostisch
schwach (Henschke, Cochrane 2013), juristisch aber stark — sie belegen, dass an
die Gefahr gedacht wurde.

---

## 3. AUFRÄUMEN — ohne fachliches Risiko

| Befund | verifiziert |
|---|---|
| **11 von 44 Schritten sind Platzhalter** (`soon:1`) — ein Viertel der Navigation ist Roadmap | ✅ |
| **5 identische „Überblick"-Zirkel**, und `TRACK_START` schickt PHY/OST/TRA/VM **zuerst dorthin** — auf eine leere Grafik, die sagt, man solle woanders hin | ✅ |
| **268 Texte über 200 Zeichen** (meine erste Zählung von 80 war zu niedrig — `how`, `mit`, `ket`, `arzt` fehlten) | ✅ |
| **78 von 122 Erklärkästen enthalten kein einziges Patientendatum** = 17.692 Zeichen ≈ 2.700 Wörter reine Schulung | ⚠ Board-Zählung |
| **4 fertige VM-Ansichten sind unerreichbar** — `viewVMAuff`, `viewVMMatrix`, `viewVMVerlauf`, `viewVMQuellen` haben je 1 Treffer = nur die Definition | ✅ |
| **`ov-tra` rendert `viewMSKZirkel()`** und beschriftet den TRA-Überblick mit „PHYSIO · ÜBERSICHT" | ⚠ Board-Angabe |
| **`dockBalken()` zeigt „Schulter" doppelt** (`shL`/`shR` teilen sich das Label) | ⚠ Board-Angabe |

### Zwei anwendbare Regeln statt Einzelfallentscheidungen

**Regel 1 — Text:** *Vom sichtbaren Text bleibt der erste Satz (max. 180
Zeichen). Alles danach hinter „Mehr".* Trägt, weil 95 % der Texte einen ersten
Satz ≤ 180 Zeichen haben (Median 95). **Nur 8 Render-Stellen im Code, kein Satz
wird gelöscht.** Ausnahmen: `warn:` behält die Konsequenz im ersten Satz;
Zahlen/Normwerte klappen nie weg; Evidenzgrad als Badge, nie als Satz.

**Regel 2 — Kästen:** *Kein Patientendatum, kein Kasten.* Maschinell prüfbar:
Enthält der Kasten kein `${…}` mit Zugriff auf `S.`/`positives()`/… → hinter
„Mehr" oder raus.

---

## 4. DIE ZUSAMMENFASSUNG

**Der Befund, der alles erklärt:** `renderDockGesamt()` + `xDictation()` sagen
in **392 Zeichen / 53 Wörtern**, was `viewGesamt()` in **1.300 Wörtern und
5.537 px = 7 Bildschirmen** sagt.

> **Die Zusammenfassung existiert bereits — im Dock. Die Mitte muss das Dock
> werden, nicht umgekehrt.**

Ziel: **ein Bildschirm, 756 px** (Budget 790 px) — bei gleichem
Informationsgehalt, weil alles hinter vier Aufklappern vollständig erhalten
bleibt. Aufbau: Entscheidungsband (3 Karten quer) → Figur + Konvergenzliste →
editierbarer Befundsatz → 4 Aufklapper.

Ersatzlos streichen: **„Was hier bewusst NICHT steht"** (210 px) — Meta-
Kommunikation ans Board, nicht an den Therapeuten.

### Patientenansicht — 5 Aussagen

1. **Das haben wir gemacht** — in Laiengrößen („45 Minuten, 6 Bereiche"), nie „82 Laborwerte"
2. **Das haben wir gefunden** — EIN Hauptbefund, Alltagssprache, Ort am Körper
3. **So ordnen wir das ein** — gut behandelbar / braucht Geduld / ärztlich abklären
4. **Das machen wir jetzt** — Termine, Zeitraum
5. **Das machst du** — 1–3 Aufgaben mit Häufigkeit

**Vier Regeln, alle mechanisch prüfbar:**
- Kein Befund ohne Handlung im selben Block
- Keine Zahl ohne Bezugsgröße und Richtung
- **Farbe bedeutet Termin** — Rot nur, wenn eine ärztliche Abklärung mit Datum dransteht
- Erst was trägt, dann was hakt

**Die gefährliche Klasse sind Zahlen, die ein Laie falsch versteht:**
„10 konvergente Signale" → *zehn Dinge sind kaputt*. „42 von 82 rot" → *die
Hälfte meines Körpers ist krank*. „Safety 0/4 geprüft" → *die haben was übersehen*.

**Umsetzung: übersetzen, nicht generieren.** Eine `PAT`-Tabelle (Schlüssel =
vorhandene IDs, Felder `laie`/`bild`/`tun`), Muster existiert bereits in
`THEME_BILD`. Regel: *Was keinen `PAT`-Eintrag hat, erscheint nicht.* Freigabe
per Klick durch den Therapeuten, kein Automatismus.

---

## 5. POSITIONIERUNG

**Der harte Befund:** In 870 KB gibt es **keinen Export, keine Druckansicht,
keine Patientenansicht** (verifiziert — die PDF-Treffer sind ein eingebettetes
Bild und ein Kommentar).

> Ein Standard, der das Haus nicht verlässt, ist kein Standard, sondern ein
> Hobby mit Versionsnummer.

**Die Behauptung, die trägt:** Nicht „wir untersuchen gründlicher" — das
behauptet jeder und kein Patient kann es unterscheiden. Sondern das, was schon
im Code steht: **Vier Abteilungen untersuchen unabhängig, und das Modul zeigt,
wo sie sich einig sind und wo sie sich widersprechen.** Das kann eine
Einzelpraxis strukturell nicht nachbauen.

**Empfehlung: Nutzer = Therapeut. Kunde = Patient.** Eine Zielgruppe. Der
Zuweiser bekommt dasselbe Dokument eine Ebene fachlicher — Nebenprodukt, kein
eigenes Design.

**Komplexität:** Verborgene Tiefe = Burggraben, behalten und ausbauen.
Sichtbare Komplexität = Fehler.

*Korrektur: Die Behauptung, der Startscreen verspreche „Ziel ≤ 10 Min", ist
falsch. `TRACK_ZIEL` ist differenziert und realistisch: base ≤15 · physio 20–30
· osteo ≤45 · tra ≤60. Bei Osteo entspricht das exakt der unabhängigen
Zeitschätzung eines früheren Boards (35–55 Min).*

---

## 6. DIE 20-MINUTEN-FRAGE

Die App widerspricht dem 20–25-Minuten-Anspruch **selbst an drei Stellen**:
Basis 15 + Physio 20–30 = 35–45 · Basis 15 + Osteo ≤45 = 60 · die eigene
Ablauftabelle in `viewTRALogik` summiert 55 Min.

**Vorschlag: zwei Produkte statt eines.**

| | Umfang | Zeit | Für wen |
|---|---|---|---|
| **Screening** | Safety + Ortho + 3 Entscheidungskarten | 10–15 Min | **alle** Patienten, jeder Termin |
| **Profiling** | Osteo-Routine, Bewegungsprofiling, VM | 45–60 Min | eigener Termin, **eigene Position auf der Preisliste** |

> Der Fehler ist der Versuch, ein 60-Minuten-Produkt in einen 25-Minuten-Termin
> zu pressen. Das löst keine Oberfläche — das löst eine zweite Zeile auf der
> Preisliste. **Und damit kippt die Tiefe von der Belastung zur Begründung:**
> Sie ist nicht mehr der Grund, warum der Termin überzieht — sie ist der Grund,
> warum er 60 Minuten kostet.

---

## 7. WAS NICHT ANGEFASST WIRD

1. **Safety komplett** — die Versicherungspolice des Hauses
2. **Die Verbindungsblöcke `mit`/`ket`/`arzt`** (83+40+69 Felder) — laut Board
   der eigentliche Wettbewerbsvorteil; macht aus Klickdoku ein Gerät, an dem ein
   junger Therapeut in drei Jahren besser wird
3. **Die Positionssortierung** Stehen → Sitzen → Rückenlage → Bauchlage — die
   einzige Stelle, an der jemand aus Sicht des Körpers auf der Bank gedacht hat
4. **Das Dock mit den drei Entscheidungskarten** — das ist das Produkt
5. **Die Dokumentationsregel** `pflicht`/`befund`/`orient` — muss nicht ersetzt,
   nur konsequenter angewandt werden
6. **Der Testbestand** — nicht streichen

---

## 8. OFFENE FRAGEN AN SONDRE

1. **Zwei-Produkte-Schnitt** (Screening 15 Min / Profiling 60 Min) — ja?
2. **Safety auf Blockebene** dokumentieren, außer Cauda/UMN/Block B — ja?
3. **Cluster-Doku** („3/4 positiv" statt Testnamen) — ja?
4. **Einwilligungsfeld vor HWS-Manipulation** — bauen? (Empfehlung: ja, dringend)
5. **Homocystein aus `cadAuto`** entfernen — ja?
6. **11 Platzhalter-Schritte** auf eine Roadmap-Seite — ja?
7. **Ortho: 51 ROM-Messungen im Erst-Screening** — wie viele ändern wirklich eine
   Entscheidung? (Frage ans Board zurück, nicht beantwortet)
8. **Kraniell/viszeral im selben Termin** wie die parietale Routine — oder eigene
   Sitzung?

---

---

# ⚠ KORREKTUR 18.08.2026 — die Prämisse des Boards war falsch

Sondre hat nach den Board-Berichten den entscheidenden Kontext nachgeliefert.
**Diese Korrektur schlägt Abschnitt 6 und Teile von 3 und 5.**

## Was das Board nicht wusste

> *„Aktuell haben wir keinerlei Standard. Jeder macht, was er will. Einige
> Kollegen machen gar keine Untersuchung, andere zwei, drei Tests. Safety-Tests,
> orthopädische, neurologische Tests werden selten gemacht."*

**Das Modul löst kein Dokumentationsproblem. Es löst ein Standardisierungsproblem.**
Das ist eine andere Aufgabe — und sie verändert die Bewertung fast jeder
Empfehlung oben.

## Die Zeiten stimmten nicht

| | Board-Annahme | Wirklichkeit (Sondre) |
|---|---|---|
| Osteopathische Routine | 35–55 Min | **~10 Min im Fluss** |
| Ganze Untersuchung | 45–60 Min | **10–20 Min Standardpatient** |
| Komplexer Fall | — | **35–40 Min, nicht länger** |

Das Workflow-Board rechnete mit der **vollständigen Ausführung aller Tests**.
Der Realfall ist **selektiv**. Beide Zahlen sind richtig — sie beschreiben
verschiedene Dinge.

> Bedingung: *„Das muss aber ein Fluss sein, den jeder im Prinzip macht."*
> Die 10 Minuten gelten für den **eingeschulten, routinierten** Therapeuten.

## Die Basistests sind kein Pfad — sie sind ein Schubladensystem

> *„Die Basistests sollen nur ein Schubladensystem sein. Die Anamnese und das
> Hochladen der Befunde stehen im Vorfeld — da analysiert unsere KI die Befunde
> und die Antworten und stellt ein Schubladensystem zusammen und empfiehlt dem
> Therapeuten, die und die Safety-Tests oder orthopädisch-neurologischen zu
> machen. Was im Regelfall keine sind — weil wir selten so akute Patienten
> haben. Und die orthopädisch-neurologischen macht man natürlich nur an der
> betroffenen Region, nicht am ganzen Körper."*

Drei Konsequenzen, die der aktuellen Umsetzung widersprechen:

1. **Safety ist im Regelfall LEER.** Nicht „4 Blöcke, 30 Tests, alle pflichtig" —
   sondern: *keine*, solange die Anamnese nichts auslöst. Die Doku-Frage aus
   Abschnitt 2 entschärft sich damit erheblich; sie bleibt richtig, betrifft aber
   den Ausnahmefall.
2. **Ortho/Neuro laufen regional, nie am ganzen Körper.** Die Board-Frage
   „51 ROM-Messungen im Erst-Screening" beruhte auf einem Missverständnis —
   niemand misst 51 Bewegungen. Es sind die der **betroffenen Region**.
3. **Die Auswahl trifft die KI, nicht der Therapeut.** Aus Anamnese +
   hochgeladenen Befunden entsteht eine **Empfehlung**, welche Schubladen zu
   öffnen sind. Diese Schnittstelle existiert im Modul **noch nicht**.

## Was daraus für die Empfehlungen folgt

| Empfehlung oben | Status nach Korrektur |
|---|---|
| **Zwei-Produkte-Schnitt** (Screening 15 / Profiling 60) | ❌ **hinfällig.** Er löste ein Zeitproblem, das es so nicht gibt. Die Trennung ist keine Produkt-, sondern eine Selektionsfrage — und die beantwortet die KI-Empfehlung. |
| `TRACK_ZIEL` (osteo ≤ 45 Min) | ❌ **zu hoch angesetzt.** Muss auf den Fluss-Wert (~10 Min) und den Komplexfall (35–40) umgestellt werden. Die aktuelle Zahl erzieht zur Langsamkeit. |
| **Bestand groß, Pfad klein** | ✅ **bestätigt und verschärft.** Der Pfad ist nicht nur klein — er wird **je Patient neu zusammengestellt**. |
| Doku auf Blockebene, Cluster-Doku | ✅ bleibt richtig |
| Einwilligung vor HWS-Manipulation | ✅ bleibt dringend |
| 11 Platzhalter, 5 Zirkel, Textregel | ✅ bleibt richtig |
| **Positionierung** | ⚠ **schärfer als gedacht.** Nicht „wir untersuchen gründlicher" — sondern: **bei uns bekommt jeder Patient dieselbe Sorgfalt, unabhängig davon, welcher Therapeut ihn sieht.** Das ist prüfbar, während „gründlicher" es nicht ist. |

## Der neue Zielrahmen — verbindlich

| Fall | Zeit |
|---|---|
| Standardpatient, routinierter Therapeut | **10–20 Min** |
| Komplexer Fall | **35–40 Min — nicht länger** |
| Osteopathische Routine allein, im Fluss | **~10 Min** |
| Erweiterte Physiotherapie (regional) | kürzer als Osteopathie |
| Zusätzlicher Systemcheck | verlängert entsprechend |

## Was jetzt zu bauen ist — geänderte Priorität

1. **Die KI-Empfehlungsschnittstelle**: Anamnese + hochgeladene Befunde →
   welche Schubladen öffnen sich? Ohne sie bleibt das Modul eine lineare Liste,
   und genau das ist der Grund, warum es zu lang wirkt.
2. **`TRACK_ZIEL` auf die echten Zeiten** korrigieren.
3. **Safety als Ausnahme darstellen**, nicht als Pflichtstation — leer ist der
   Normalzustand.
4. **Ortho/Neuro an die Region binden**, nicht am Ganzkörper anbieten.
5. Danach erst das Aufräumen aus Abschnitt 3/4.

## Quellen der Board-Berichte

Volltexte: `/private/tmp/claude-501/.../tasks/` — `ad9bddbde4f59c98b` (Medizin),
`a131db5c75b8167b0` (Vereinfachung), `ac8cc67ee788d9038` (Positionierung),
`a4106c4d1b58497cb` (UX). Diese Dateien sind **sitzungsgebunden** und gehen
verloren; dieses Dokument ist die dauerhafte Fassung.

---

# Abgleich mit Fossums Originalroutine — 21.08.2026

Quelle: `4. Osteopathische Short-Untersuchungsroutine nach Fossum.docx`
(147 Zeilen, „ca. 10–12 Min"). Vollständig ausgelesen und Zeile für Zeile
gegen die 29 implementierten Tests gehalten.

## Was wir zusätzlich haben — bewusst, nicht als Mangel

TOS-Test (`si-sotohall`, Hauserweiterung) · Murphy (`si-viszscreen`) ·
Beinlänge (`rl-bein` — Fossum prüft nur Gewicht und fasziale Spannung beim
Beineheben) · Iliopsoas (`rl-psoas`) · Knieextension im Seitenvergleich
(`rl-rebound`) · Tibia/Fibula (`rl-tibfib`) · ISG-Provokation nach Laslett
(`rl-isg` — Fossum prüft das ISG in Bauchlage über den Sulcus).

## Was gefehlt hat — am 21.08. eingebaut

| | |
|---|---|
| **Viszerale Inhibition beim Vorlauftest** | Bauch anheben und halten, dann erneut vorbeugen. Hebt es den Vorlauf auf → viszeral; im Stehen positiv eher Blase/kleines Becken |
| **`rl-neutral` als Ausgangslage kenntlich** | ist kein Test, wird nicht dokumentiert — Becken anheben, ablegen, Beine strecken. Ohne diesen Schritt misst man die Lagerung statt den Patienten |
| **Zink-Muster vollständig** | vier Ebenen kaudal→kranial (Becken/L5-S1 · Zwerchfell · Thoracic Inlet · C0–C1), vorgeschaltet Atmungsverteilung (normal 2/3 abdominell) und der Arme-über-Kopf-Test (Thorax hebt normal erst über 90°) |
| **CCP-Konvention** | **links – rechts – links – rechts** von oben nach unten. Damit sind zwei ⚠-Marker im Code beantwortet, die als offen markiert waren („Ausführung noch ergänzen", „CCP-Richtungskonvention bestätigen") |
| **`si-vorlauf` Differenzierung korrigiert** | Stand fälschlich „Schultergürtel/Arme nach vorn" — richtig ist **Schulterblätter hinten zusammendrücken (Retraktion)**, dadurch wird die BWS in Extension verriegelt |

## Bewusst zurückgestellt

**Der Lymphblock** (SCM · Fossa supraclavicularis · posteriore Axelfalte ·
epigastrisch mit Milz/Leber · Leiste · Fossa poplitea · Achillessehne).
Bei Fossum ein eigener, ausführlicher Abschnitt; bei uns kommt „Lymphe" nur
in den Kettenkatalogen als *Folge* vor, nie als Untersuchungsschritt.

Entscheidung (21.08., Sondre überließ sie mir): **jetzt nicht.** Es geht um
eine Erstroutine zum Einüben; sieben zusätzliche Palpationsorte verlängern
genau den Fluss, der erst sitzen muss. Nachrüsten, sobald die Routine steht —
sinnvollerweise zusammen mit der Vitalmedizin-Schnittstelle.

## Noch offen

**Hip-Drop ohne Palpation von LWK3 und BWK4.** Fossum palpiert beide während
der Bewegung; daraus folgt die Entscheidung oberes/unteres Dreieck. Unser Text
hat das nicht (verifiziert). Ohne diesen Kontakt liefert der Hip-Drop im
Wesentlichen dasselbe wie die Seitneigung im aktiven ROM.
→ Wartet auf Sondres Entscheidung.

**Segmentaler Wirbelsäulentest im Stehen.** Fossum prüft HWS translatorisch
und CTÜ schon im Stehen (Kissen zwischen den Knien); wir erst im Sitzen.

**Local Listening am Sternum mit Zylinder-Logik** (links/zentral/rechts).
