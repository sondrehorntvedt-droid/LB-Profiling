# Vom Profiling zum Behandlungsplan — das Gesamtbild

> **Zweck dieser Datei:** festhalten, **wofür** das Profiling-Modul da ist und was
> aus seinen Ergebnissen entsteht. Jeder Test im Modul muss sich an dieser Kette
> messen lassen — ein Test ohne Entscheidungsfolge gehört nicht hinein.

---

## 1. Die Kette

```
ANAMNESE            →   PROFILING          →   THERAPIEPLAN   →   BEHANDLUNGSPLAN   →   ERGEBNISSE
Ziele & Beschwerden     Status quo             Roadmap            OKR                   Verlauf über Zeit
(eigenes Modul)         (DIESES Modul)         (wer/wie oft)      (was/womit)           (eigenes Modul)
```

**Grundsatz (Sondre):** *„Warum testen wir generell? Jeder Test muss uns helfen in
eine zukünftige Entscheidung — über was, wie und wie intensiv behandelt wird."*
Ein Test ohne klaren Mehrwert für diese Entscheidung wird nicht gemacht.

---

## 2. Was das Profiling-Modul leistet — und was nicht

| | |
|---|---|
| ✅ **Status quo festlegen** | Safety, Struktur/Region, Ausmaß, Belastbarkeit |
| ✅ **Test-Historie** | wer hat was wann getestet, was ist erneut fällig |
| ❌ **Verlaufs-Dashboards** | gehören ins Modul „Ergebnisse" (s. Abschnitt 5) |
| ❌ **Techniken festlegen** | gehört in den Behandlungsplan / das Doku-Modul |

> ⚠ **Abgrenzung, die leicht verwischt:** Die Test-Historie im Profiling zeigt
> *„was wurde schon getestet und ist es noch gültig"* — sie dient der **aktuellen**
> Untersuchung. Die **Entwicklung über Jahre** (Schmerzkurven, Laborverläufe,
> ROM-Tendenzen) gehört ins Ergebnisse-Modul. Im Profiling nur so viel Verlauf,
> wie für die heutige Entscheidung nötig ist.

---

## 3. Der Therapieplan (Roadmap)

Entsteht direkt aus dem Profiling. Vier Fragen:

| Frage | Inhalt |
|---|---|
| **Welche Abteilungen?** | OST · PHY · TRA · VM — welche laufen **parallel**? |
| **Prognose** | geschätzte Sitzungszahl je Abteilung |
| **Frequenz** | 1×/Woche … 5×/Woche |
| **Welche Therapeut:innen?** | Eignung **und Kapazität** |

---

## 4. Der Behandlungsplan — OKR-Struktur

Die Doku ist wie ein klassisches OKR aufgebaut, nur detaillierter. **Für alle
Abteilungen dieselbe Logik.**

| Ebene | Bedeutung | Beispiel (Osteopathie) |
|---|---|---|
| **Objective** | das **Ziel** — kommt aus der Anamnese | „Wieder schmerzfrei über Kopf trainieren" |
| **Key Result** | **Struktur · Region · System**, das behandelt werden muss, um das Ziel zu erreichen | BWS · Rippen · Zwerchfell · Atmungssystem · 1. Rippe · Thoracic Inlet · Levator scapulae · Rhomboidei |
| **Key Step** | **mit welcher Technik** die jeweilige Struktur behandelt wird | HVLA, MET, Faszientechnik, … |

**Wichtig:** Die Key Results werden im Profiling **markiert/ausgewählt** — die
somatischen Dysfunktionen, Regionen und Systeme, die der Befund ergibt, sind
genau die Kandidaten dafür.

**Heute manuell, später vorgeschlagen:** Langfristig schlägt das System die OKRs
aus Testergebnissen, Haltung, somatischen Dysfunktionen und Testbatterien vor —
**der Therapeut kann ergänzen, ablehnen und anpassen.** Vorschlag, kein Automatismus.

### Je Abteilung — wohin die Ergebnisse führen

| Abteilung | Ergebnisse → konkrete Maßnahmen |
|---|---|
| **OST / PHY** | Strukturen/Regionen → Techniken (Key Steps) |
| **VM** | Laborwerte → Ernährung · Supplementierung · Protokolle · Infusionen · Photostimulation · Cupping · IHHT · Mikrostrom · Kombinationen · Biohacks — **und: was macht der Patient zu Hause, was hier?** |
| **TRA** | Testergebnisse → sehr gezielter Trainingsplan |

---

## 5. Das Modul „Ergebnisse" (Arbeitstitel) — noch zu bauen

Getrennt vom Profiling. Zeigt den **Verlauf über die Behandlung**:
Schmerzskala, Blutbild-Entwicklung über mehrere Messungen, ROM, Kraft und weitere
Parameter — als **Dashboards mit Grafiken, Kurven und Tendenzen**.

Der Name steht noch nicht fest („Erfolge" / „Ergebnisse").

---

## 6. Konsequenz für die Gestaltung des Profilings

1. **Das rechte Dock zeigt, was zu einer Entscheidung führt** — deshalb ist es als
   Kette *Dürfen wir? · Was? · Wie intensiv?* gebaut, nicht als Befundliste.
2. **Jeder neue Test** muss beantworten: Welche Entscheidung ändert er?
3. **Der Übergang zum Behandlungsplan** ist die Stelle, an der die markierten
   Strukturen zu Key Results werden — sie muss im Modul sauber vorbereitet sein.

---

## 7. Subjektiv ≠ objektiv — und das ist gewollt

**Grundsatz Lindebergs: „Der Schmerz lügt."** Schmerz zeigt an, *dass* eine
Struktur leidet — nicht, *warum*. Die Ursache liegt oft woanders. Das ist
dieselbe Logik wie **ACP vs. AGR** in der Fossum-GOA: der Ort der Wahrnehmung
ist selten der Treiber.

Deshalb ist die Abweichung zwischen Selbsteinschätzung (7 Faktoren, Anamnese)
und objektivem Befund (Profiling) **kein Widerspruch, sondern ein eigener
Befundtyp** — beide Richtungen sind klinisch wertvoll:

| Konstellation | Bedeutung | Konsequenz |
|---|---|---|
| subjektiv schlecht **+** objektiv auffällig | Leidensdruck ist belegt | **Priorität** — hier zuerst behandeln |
| subjektiv gut **+** objektiv auffällig | **stumme Einschränkung** | **Trotzdem behandeln** — sie erzeugt anderswo Beschwerden oder wird später zum Problem (Prävention, Kaskade unterbrechen) |
| subjektiv schlecht **+** objektiv unauffällig | Ursache liegt woanders | Weitersuchen — andere Region, anderes System, andere Abteilung |
| subjektiv gut **+** objektiv unauffällig | unauffällig | keine Maßnahme |

> **Nicht die Beschwerdefreiheit des Patienten begrenzt die Behandlung, sondern
> der Befund.** Eine Bewegungseinschränkung wird auch dann behandelt, wenn sie
> den Patienten nicht stört — um Folgeprobleme zu vermeiden.
