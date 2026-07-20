# Urin — Parameter-Katalog

> Referenzen aus der Literatur (Säure-Basen-Tagesprofil, Standard-Urinstatus). **Kein** Patient-Seed — Urin ist Zukunft.
> Besonderheit: der **pH wird als Tagesprofil** mehrfach täglich über 5–7 Tage gemessen — bewertet wird der **Rhythmus/die Schwankung**, nicht der Einzelwert.

## A · pH-Tagesprofil (Säure-Basen)
| id | Parameter | Einheit | Referenz | Bedeutung |
|---|---|---|---|---|
| `urin_ph` | Urin-pH (Einzelmessung) | pH | 5,0–7,5 | Gesunder Urin-pH schwankt über den Tag. Morgenurin sauer (5,0–6,5), nach Mahlzeiten „Basenflut" > 7. |
| `urin_ph_morgen` | pH 1. Morgenurin | pH | 5,0–6,5 | Nüchtern, physiologisch leicht sauer (nächtliche Säureausscheidung). |
| `urin_ph_schwankung` | pH-Schwankungsbreite (Tag) | pH | ≥ 1,0 | **Der Rhythmus ist das Gesunde.** Flaches, dauerhaft saures Profil → Regulationsstarre / Übersäuerungstendenz. |

**Messprotokoll:** mehrmals täglich (morgens · vormittags · mittags · nachmittags · abends) über 5–7 Tage, Indikatorstreifen.

## B · Salz & Konzentration
| id | Parameter | Einheit | Referenz | Bedeutung |
|---|---|---|---|---|
| `urin_spez_gewicht` | Spezifisches Gewicht | — | 1,010–1,025 | Konzentration/Flüssigkeitshaushalt und Maß der gelösten Salze. |
| `urin_chlorid` | Chlorid / Kochsalz | mmol/l | — (spiegelt Zufuhr) | Folgt der Kochsalzaufnahme; kein fester Zielbereich im Spontanurin. |
| `urin_widerstand_bev` | Elektrischer Widerstand (BEV n. Vincent) | Ω·cm | — | Naturheilkundlicher „Salz-/Mineral"-Terrain-Wert (Bioelektronik nach Vincent, mit pH & Redox). ⚠ pseudomedizinisch, nur orientierend — nicht als validierter Wert führen. |

## C · Urin-Basisstatus (Teststreifen, schulmedizinisch etabliert)
| id | Parameter | Einheit | Referenz | Bedeutung |
|---|---|---|---|---|
| `urin_protein` | Protein / Eiweiß | — | negativ | Niere, Blutdruck. Positiv → abklären. |
| `urin_glukose` | Glukose | — | negativ | Zuckerstoffwechsel/Diabetes. |
| `urin_keton` | Ketone | — | negativ | Fasten/Stoffwechsel (ketogen, Hunger). |
| `urin_blut` | Blut / Erythrozyten | — | negativ | Harnwege/Niere. |
| `urin_leukozyten` | Leukozyten | — | negativ | Infekt der Harnwege. |
| `urin_nitrit` | Nitrit | — | negativ | Hinweis auf bakteriellen Harnwegsinfekt. |
| `urin_urobilinogen` | Urobilinogen | — | negativ/normal | Leber/Galle. |
| `urin_bilirubin` | Bilirubin | — | negativ | Leber/Galle. |

**Ampel:** Teststreifen normalerweise negativ; Positiv → ärztlich abklären (keine Organdiagnose durch uns).
