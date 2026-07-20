# Geräte-Diagnostik — Katalog (TRA + abteilungsübergreifend)

> Die 9 Geräte, deren Messwerte ins Profiling fließen. Jedes braucht eine **Schnittstelle** (Import statt Abtippen). Status ehrlich markiert.

| Gerät | Was gemessen wird | Wohin / Nutzen | Status |
|---|---|---|---|
| Scaneca | 3D-Körperscan: Umfänge (cm) · Körperwerte (Gewicht, Magermasse, FFMI, BMI, Körperfett %, Taille/Hüfte, Grundumsatz) · Balance (Fußdruck L/R) · Haltungs-Avatare mit Raster & Landmarken | Basis Schritt 4 (Typologie/Haltung) · Gesamtbefund (Vitalparameter) · Somatotyp (Ektomorphie 100 % aus Scan; Meso braucht 2 Caliper-Werte) | ⚠ Report ist Bild-PDF ohne Textlayer → Auto-Import unmöglich, **Datenexport (CSV/JSON/API) nötig** |
| Multiscan Pro | Körperkomposition + tiefe medizinische Analyse (Messumfang mit Sondre bestätigen) | VM (Vitalmedizin) — laut Sondre sehr entscheidend; auch OST/PHY/TRA relevant | Platzhalter — Messumfang & Bediener offen |
| Mobee | Bewegungsausmaß in Grad, digital sofort erfasst (ein/mehrere/alle Gelenke) | Basis (alle 3 manuellen Abteilungen) · TRA Schritt 4 (ROM → L/R-Felder, Norm/Seitendiff/10°-Regel automatisch) · OST Wirknachweis (vorher/nachher) | Platzhalter — **höchster Hebel** (Schritt 4 = längster Block, reines Messen/Abtippen) |
| VO₂max | Ausdauer / Metabolik (Spiroergometrie? — Gerät & Umfang mit Sondre bestätigen) | TRA (neue Ausdauer-Schublade) · VM (Ausdauer ↔ Energy-Knoten IFM) | Platzhalter — Schnittstelle geplant |
| Vald DynaMo | Isometrische Kraft in Newton [N] — ISO Griffkraft sitzend, 2–3× pro Hand | Schritt 6 Kraftdiagnostik (L/R in N, Asymmetrie < 10 %) | Feld vorhanden, Schnittstelle geplant. Fehlt: Griffkraft-Normtabelle (Geschlecht × Alter, nur als Bild) |
| ForceFrame | Kraftmessung (Umfang mit Daniel bestätigen) | Schritt 6 Kraftdiagnostik — erweitert über Griffkraft hinaus | Platzhalter — Schnittstelle geplant |
| Volt | Kraftmessung (Umfang mit Daniel bestätigen) | Schritt 6 Kraftdiagnostik | Platzhalter — Schnittstelle geplant |
| Biodex | Kraftmessung (Umfang mit Daniel bestätigen) | Schritt 6 Kraftdiagnostik · Return-to-Sport (klassisches Einsatzfeld) | Platzhalter — Schnittstelle geplant |
| Schnell | Kraftmessung (Umfang mit Daniel bestätigen) | Schritt 6 Kraftdiagnostik | Platzhalter — Schnittstelle geplant |

**9 Geräte.** Scaneca · Multiscan Pro · Mobee · VO₂max = eigenständige Messungen; Volt/ForceFrame/Biodex/Schnell = alles Kraftmessungen (Sondre). Produkt-Roadmap (Return-to-Activity/Sport, UX/OX/Wirbelsäule) liegt in `Lindebergs Profiling DB/06_TRA_Bewegungsprofiling.md`.
