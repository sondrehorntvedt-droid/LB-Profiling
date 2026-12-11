# Übergabe an die Entwicklung — Stand 11.12.2026

> **Zuerst lesen.** Dieses Dokument sagt in fünf Minuten, was sich geändert hat,
> was zuerst zu lesen ist und welche eine Entscheidung alles andere bestimmt.

---

## 1. Was dieses Paket enthält

| Datei / Ordner | Was es ist |
|---|---|
| `HANDOFF_PROGRAMMIERER.md` | **Die Spezifikation.** Modulgrenze, Schnittstellen, Datenmodell |
| `HANDOFF_TECHNIK.md` | Technischer Teil: Supabase-Schema, RLS, Versionierung |
| `KONZEPT_AVATARE_UND_OKR.md` | **Neu.** Die Zielarchitektur: Befunde auf Avataren statt Testergebnisse |
| `BOARD-BEFUND-2026-08.md` | Fachliche Entscheidungen mit Begründung und Quellen |
| `content/` — 69 Dateien | **Alle Datenbanken**: Safety, Basistests je Region, Lindebergs Way, Osteo-Routine, Ketten, OKR-Katalog, Schnittstellen |
| `index.html` | Das Mockup, Komplettversion mit Ausbaustufen 1–4 |
| `routine.html` | Übungsfassung fürs Team — **nicht nachbauen**, das ist ein Lernwerkzeug |
| `tests_export.json` · `seed_tests.sql` | 232 Tests maschinenlesbar + fertiges SQL |
| `okr_katalog.json` | 226 Key Results, 336 Key-Step-Zeilen aus der bestehenden Abrechnung |

---

## 2. Die eine Entscheidung, die alles bestimmt

**Befunde werden an Strukturen gespeichert, nicht als Testergebnisse.**

```jsonc
// NICHT so
{ "test_id": "st-vorlauf", "ergebnis": "positiv rechts" }

// Sondern so
{ "struktur": "ilium", "seite": "rechts", "befund": "SD",
  "quelle": ["st-vorlauf", "si-vorlauf", "bl-sakrum"] }
```

Warum das zählt: Ein Test ist nur ein Schritt auf dem Weg zu einem Befund. Die
Akte braucht das Ziel, nicht den Weg — so verlangt es § 630f Abs. 2 BGB
(*„die aus fachlicher Sicht wesentlichen Maßnahmen und deren Ergebnisse"*), und
so will es die Praxis. Die markierten Strukturen werden anschließend ohne
Zwischenschritt zu **Key Results** des Behandlungsplans; 84 % der
Strukturkürzel stimmen bereits mit dem bestehenden OKR-Katalog überein.

**Ein späterer Wechsel wäre ein Umbau, kein Patch.** Details und die drei
Ausnahmen, die test-zentriert bleiben müssen, stehen am Ende von
`HANDOFF_PROGRAMMIERER.md`.

---

## 3. Was seit dem letzten Stand dazugekommen ist

Falls ein älterer Stand vorliegt — hier die Änderungen, nach Gewicht sortiert:

### Architektur und Konzept
- **Risikoprofil aus der Anamnese** (`ANAM.risiko`): Die Safety-Blöcke sind
  kein Pflichtprogramm mehr, sondern ein Schubladensystem. Die Anamnese
  entscheidet, welcher Block überhaupt nötig ist — der Normalfall beim
  planbaren Patienten ist: keiner.
- **Architekturentscheidung struktur-zentriert** (s. o.)
- **Konzept Avatare und Layer**: Skelett · Muskeln & Faszien · Organe · und als
  neue Idee ein **Vorgeschichte-Layer** aus Anamnese und Arztbriefen
  (Hüft-TEP, Kreuzband, Versteifung, Stents)

### Inhalt
- **Suchraster für alle 29 Tests**, 191 Kategorien: was ein Test aussagt, was
  **nicht**, Reliabilität mit Quelle, Fehlerquellen, wie weiter
- Osteopathische Routine gegen die Primärquelle abgeglichen; viszerale
  Inhibition, Zink-Muster vollständig, Hip-Drop mit Palpation L3/T4
- Rückenlage streng kaudal → kranial sortiert (sprang vorher dreimal)
- Segmentauswahl: welcher Wirbel, welche Rippe, welcher Fußknochen

### Oberfläche
- **Ausbaustufen 1–4**: Das Modul wächst mit dem Therapeuten, statt am ersten
  Tag alles zu zeigen
- Befundfigur und Lastbalken im Entscheidungs-Dock
- Diktat gegliedert; dabei ein Fehler behoben, bei dem die Zwischenablage
  weniger enthielt als die Anzeige

### Anamnese-Modul (eigenes Repo `LBAnamnese`)
- `HWS-D-003`: die 5D/3N-Warnzeichen einzeln statt als Sammelfrage
- `HWS-D-004`: akuter Stimulanzienkonsum
- `RF003-Q5`: i.v.-Konsum unter Red Flag „Vertebrale Infektion"
- Regelwerk neu erzeugt: `2026.08.05-1`, 839 Fragen
- Alles dokumentiert in `SICHERHEITSFRAGEN-STAND.md`

---

## 4. Leseempfehlung in dieser Reihenfolge

1. **Dieses Dokument** (fertig)
2. `HANDOFF_PROGRAMMIERER.md` — besonders den **letzten Abschnitt**
3. `KONZEPT_AVATARE_UND_OKR.md` — wohin es geht
4. `seed_tests.sql` + `tests_export.json` — die Datenbasis
5. `content/18_Schnittstelle_Profiling_zu_Folgemodulen.md` — der OKR-Anschluss
6. Das Mockup `index.html` im Browser öffnen, oben rechts **Stufe 4** wählen

`BOARD-BEFUND-2026-08.md` ist Nachschlagewerk, kein Durchleser — dort steht,
*warum* fachliche Dinge so entschieden wurden.

---

## 5. Zwei Dinge, die leicht falsch verstanden werden

**`routine.html` ist nicht die Vorlage.** Das ist ein eigenständiges
Übungswerkzeug für die Therapeuten, damit sie die Routine vor dem Rollout
einüben können. Es wird nicht nachgebaut.

**Das Mockup hat keine Persistenz.** Kein `localStorage`, keine API, keine
Anmeldung — das ist Absicht. Es beschreibt Verhalten und Oberfläche, nicht die
Implementierung. Die Datenhaltung ist in `HANDOFF_TECHNIK.md` beschrieben.

---

## 6. Offene Punkte, die noch entschieden werden

- Nutzt die Trainingsabteilung dasselbe Avatar-Modell? Ihre Befunde sind
  Bewegungsmuster und Messwerte, keine Strukturrestriktionen.
- Wie kommt ein mehrdimensionaler Befund in einen Klick (Struktur + Seite +
  Art + Gruppe), ohne dass ein Formular aufgeht?
- Wie werden vier Abteilungen auf einem Avatar sichtbar, ohne das Bild zu
  überladen?
- Der Lymphblock der Untersuchungsroutine ist bewusst zurückgestellt.
- `HWS-D-002` im Anamnese-Modul: wird nicht mehr gefragt, der Auswertungspfad
  bleibt für Altdaten erhalten. Nach der Migration entfernen.
