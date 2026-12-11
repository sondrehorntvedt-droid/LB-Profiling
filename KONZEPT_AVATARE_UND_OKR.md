# Vom Befund zum Behandlungsplan — Avatare, Layer und der OKR-Anschluss

> **Status: Konzept des Praxisinhabers (11.12.2026), nicht entschieden.**
> Es ist hier festgehalten, weil es das Datenmodell bestimmt — ein späterer
> Wechsel wäre ein Umbau, kein Patch. Zwei Panels prüfen es gerade; ihre
> Ergebnisse werden unten ergänzt.

---

## 1. Die Kette, um die es geht

```
Anamnese + hochgeladene Befunde
   → KI leitet ein RISIKOPROFIL ab
      → empfiehlt, welche Tests nötig sind (Schubladensystem)
         → Untersuchung erzeugt BEFUNDE an Strukturen
            → Befunde werden KEY RESULTS im Behandlungsplan
               → es fehlt nur noch der KEY STEP: welche Technik
```

Der Satz des Inhabers dazu: *„Dann hat man die Vorarbeit für die OKRs gemacht,
und am Ende fehlen nur die Key Steps."*

---

## 2. Was in der Untersuchung tatsächlich gefunden wird

Nicht Testergebnisse — **Befunde an Strukturen**, in vier Gruppen:

| Gruppe | Was dort steht | Tiefe |
|---|---|---|
| **Typologie & Haltung** | Was löst die Symptome aus, welche Systeme oder Regionen werden überlastet | Fallebene, nicht Struktur |
| **Gelenke / somatische Dysfunktion** | Welche Gelenke sind bewegungseingeschränkt. Einzelnes Gelenk, Gruppe von Wirbeln, schmerzhaft oder chronisch blockiert | **bewusst flach** — „welche Gelenke", bei Sakrum/ISG mit Seite. Keine Läsionstypisierung (ERS/FRS/NSR) aus Zeitgründen |
| **Muskeln & Faszien** | Welche Regionen mitbehandelt werden müssen | Region, nicht Einzelmuskel |
| **Organe** | Viszerale Befunde — **einschließlich des Weichteilgewebes um ein Organ** (Beispiel: Omentum minus zwischen Magen und Leber, für Funktion und Durchblutung) | Organ + umgebendes Gewebe |

Dazu gehören **Schädel, Kiefergelenk und Suturen** — osteopathisch also alle
drei Systeme: **parietal, viszeral, kraniell**.

> **Entscheidend:** „Der Vorlauftest positiv rechts" ist für die Akte
> uninteressant. Er ist ein Schritt auf dem Weg zu „Ilium rechts restriktiv".
> Dokumentiert wird das Ziel, nicht der Weg. Das deckt sich mit § 630f Abs. 2
> BGB und mit der Dokumentationsregel des Advisory Boards
> (→ `BOARD-BEFUND-2026-08.md` §2).

---

## 3. Die Avatare

Der Befund wird **auf einer Körperdarstellung markiert**, nicht in ein
Testformular eingetragen. Mehrere Layer, umschaltbar:

| Layer | Inhalt | Status im Mockup |
|---|---|---|
| **Skelett** | Gelenke, Wirbel, Rippen, Sakrum/ISG, Schädel, Suturen | ✅ vorhanden (`S.mapLayer='skelett'`) |
| **Muskeln & Faszien** | myofasziale Regionen | ✅ vorhanden (`S.mapLayer='myo'`) |
| **Organe** | viszerale Befunde + periorganisches Weichteilgewebe | ❌ fehlt |
| **Vorgeschichte** | aus Anamnese und Arztbriefen | ❌ fehlt, neue Idee |

### Der Vorgeschichte-Layer

Neue Idee des Inhabers und möglicherweise der wertvollste Teil: Ein Layer, der
**nicht zeigt, was heute gefunden wurde, sondern was früher passiert ist** —
aus Anamnese und hochgeladenen Befunden:

- Hüft-TEP · vorderes Kreuzband · Wirbelsäulenversteifung
- Herz-OP mit Stents
- internistische und radiologische Befunde

*„Dass man das in einem Bild sieht."*

Das macht die **Schnittstelle Anamnese → Diagnostik** zur zentralen
Bauaufgabe: Die Anamnese liefert nicht nur Text, sondern verortbare Fakten.

---

## 4. Warum das die Dokumentation schnell macht

Die Randbedingung ist hart: **20–40 Minuten für die ganze Untersuchung
inklusive Dokumentation.** Der Weg dorthin, laut Inhaber:

1. **Selten Safety** — nur was das Risikoprofil empfiehlt. Der Normalfall ist
   kein Safety-Block (→ bereits umgesetzt, `ANAM.risiko`).
2. **Selten Neuro** — aber es muss vorkommen können.
3. **Ortho nur am betroffenen Gelenk**, nie am ganzen Körper.
4. **Die osteopathische Routine bzw. der Lindebergs Way dagegen am ganzen
   Körper** — dort geht es gerade um die Zusammenhänge.
5. **Dokumentation per Klick auf die Struktur oder per Spracherkennung**, nicht
   über Formulare.

---

## 5. Der OKR-Anschluss

Die markierten Strukturen **sind** die Key-Result-Kandidaten. Der Abgleich ist
bereits geprüft: **84 % der Strukturkürzel des Moduls stimmen mit dem
OKR-Katalog überein** (`OS-OCC`, `TMG`, `M-MAS` …) →
`content/18_Schnittstelle_Profiling_zu_Folgemodulen.md`.

Der Inhaber möchte den Behandlungsplan um zwei Felder erweitern, die heute
fehlen:

- **Wie hängt der Befund mit der Symptomatik zusammen?**
- **Gibt es Ketten?**
- **Wie will der Therapeut oder Trainer es angehen?**

Begründung: *„Das ist wichtig für die interne Kommunikation, damit alle an
einem Strang ziehen."* Bei vier Abteilungen an einem Patienten ist die
Begründung eines Key Results so wichtig wie das Key Result selbst.

---

## 6. Offene Fragen

1. **Training (TRA):** Soll die Abteilung dasselbe Avatar-Modell nutzen? Ihre
   Befunde sind Bewegungsmuster und Messwerte, keine Strukturrestriktionen.
2. **Wie kommt ein mehrdimensionaler Befund in einen Klick?** Struktur + Seite
   + Art (restriktiv/schmerzhaft/chronisch) + Gruppe vs. Einzelsegment — ohne
   dass ein Formular aufgeht.
3. **Vier Abteilungen auf einem Avatar** — Übereinstimmung und Widerspruch
   sichtbar machen, ohne das Bild zu überladen.
4. **Vorgeschichte sauber trennen** — eine Hüft-TEP darf nie wie ein heutiger
   Befund aussehen.

---

## 7. Was für Julian jetzt zählt

**Das Datenmodell struktur-zentriert anlegen, auch wenn die Avatare später
kommen.** Die Layer sind eine Darstellungsfrage; die Struktur als
Primärschlüssel ist eine Modellfrage. Details und Ausnahmen (Safety,
Messwerte, Provokationscluster) in `HANDOFF_PROGRAMMIERER.md`, letzter
Abschnitt.
