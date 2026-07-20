# Ketten-Katalog — „der Schmerz ist hier, die Ursache könnte dort sein" (ENTWURF)

> **Zweck:** der **operative Katalog**. `11` erklärt die Mechanismen, `12` (diese Datei) listet die **einzelnen Ketten** — maschinenlesbar aufgebaut, damit die Software bei einem Befund oder Symptom **gezielt einzelne** Hypothesen einblenden kann.
> **Bedienprinzip (Sondre):** *nicht* alles gleichzeitig zeigen. Der Katalog liegt im Hintergrund; passt eine Kette zur Region oder zum Symptom, taucht sie **einzeln als klärende These** auf.
> **Evidenzampel** wie in `11`: **A** gesichert · **B** plausibel/klinisch reproduzierbar · **C** osteopathisches Modell.
> **Status: DRAFT** — Sondre liest gegen.

## Feldschema (für die Portierung nach Supabase)
`id · region · beschwerde · quelle · mechanismus · grad · test · flagge`
- **region** = wo der Patient es spürt (Trigger für das Einblenden)
- **quelle** = wo man nachsehen soll
- **flagge** = wann es *nicht* osteopathisch ist, sondern ärztlich

---

## A · Kopf · Gesicht · Kiefer

| id | Beschwerde | Mögliche Quelle | Mechanismus | Grad | Testkonsequenz | Rote Flagge |
|---|---|---|---|---|---|---|
| K01 | Kopfschmerz occipital/frontal | **obere HWS C1–C3** | **Trigeminozervikaler Komplex**: Afferenzen von C1–C3 und allen drei Trigeminusästen konvergieren am Nucleus caudalis → bidirektionaler Austausch, Nacken wird als Kopf/Gesicht wahrgenommen | **A** | C0–C3 segmental, subokzipitaler Tonus, N. occipitalis major | Donnerschlag, neurologische Ausfälle, Fieber |
| K02 | Gesichtsschmerz, „Trigeminusgefühl" | obere HWS, N. occipitalis major | dieselbe Konvergenz, Richtung Nacken → Gesicht; belegt bei GON-Entrapment | **A/B** | C1–C3, GON-Austrittspunkt | echte Trigeminusneuralgie → Arzt |
| K03 | Kopfdruck, „Nebel", Druck hinter den Augen | **subokzipitaler venöser Abfluss** | SCS (subokzipitaler cavernöser Sinus) als Hauptabflussweg; Myodural Bridge (RCPmi/RCPma → Dura) verändert sein Volumen | **B** | OA, subokzipital, Kondylen, Inlet | Stauungspapille, Visusverlust → Arzt |
| K04 | Kiefer-/CMD-Beschwerden | **HWS, Zungenbein, oberer Thorax** | Konvergenz C1–C3 ↔ Trigeminus; muskuläre Kette Kiefer–Hyoid–Sternum | **B** | TMJ, HWS, Hyoid, Inlet | |
| K05 | Ohrgeräusch, Druck im Ohr | **Os temporale, TMJ, HWS** | Nachbarschaft TMJ/Meatus, Temporale-Mechanik, zervikale Konvergenz | **C** | Temporale, TMJ, C0–C2 | einseitiger Hörverlust, pulsatil → Arzt |
| K06 | **Schwindel, Unsicherheit** | **obere HWS** | Zervikale Propriozeption konvergiert mit vestibulärem und visuellem Input in den Vestibulariskernen; die obere HWS hat eine der höchsten Propriozeptorendichten des Körpers → **sensorischer Mismatch** | **B** | C0–C3, Bewegungssinn, Okulomotorik | Drehschwindel + Nystagmus, Hörverlust, neurologisch → Arzt |
| K07 | Migräne mit Nackenbeteiligung | obere HWS als Modulator | TCC-Konvergenz; Nackenschmerz ist häufig Teil der Migräne, nicht nur Auslöser | **B** | C0–C3 — als Modulation, **nicht** als Migräneheilung kommunizieren | Aura-Wandel, erstmalig > 50 J. → Arzt |

## B · Nacken · HWS

| id | Beschwerde | Mögliche Quelle | Mechanismus | Grad | Testkonsequenz | Rote Flagge |
|---|---|---|---|---|---|---|
| H01 | **HWS-Beschwerden allgemein** | **oberer Thorax T1–T4, 1. Rippe, Inlet, Schultergürtel** | „Hidden driver": biomechanisch (Thoracic Ring, Littlejohn) + respiratorisch-zirkulatorisch | **B** | **Vor** zervikaler Behandlung: Inlet, obere Rippen, Schultergürtel, Atmung | |
| H02 | Nackenschmerz mit Armausstrahlung | **C5–T1 Wurzel** oder TOS | radikulär vs. TOS unterscheiden | **A** | Neuro-Screening, TOS-Serie, Wurzeltests | Kraftverlust, Reflexausfall → Arzt |
| H03 | Nackensteife + Kieferbefund | Kiefer, Zungenbein | absteigende myofasziale Kette | **C** | TMJ, Hyoid, subokzipital | |
| H04 | Nackenschmerz + Reflux/Zwerchfell | **Zwerchfell, Ösophagus T3–T6** | Phrenicus C3–C5; viszerosomatische Konvergenz | **B** | Zwerchfell, Hiatus, obere BWS, OA | |
| H05 | einseitiger Nacken-/Schulterschmerz re | **Leber/Galle** | phrenische Afferenz vom subdiaphragmalen Peritoneum → C3–C5 | **A** (Referral) | Murphy, Rippenbogen re, Lebermobilität | Ikterus, Gewichtsverlust, Fieber → Arzt |
| H06 | einseitiger Schulterschmerz li, akut nach Trauma | **Milz (Kehr-Zeichen)** | phrenische Afferenz | **A** | **keine Osteopathie — sofort ärztlich** | **Milzruptur** |

## C · Schulter · Arm · Hand

| id | Beschwerde | Mögliche Quelle | Mechanismus | Grad | Testkonsequenz | Rote Flagge |
|---|---|---|---|---|---|---|
| S01 | **kalte, livide, schwere Hand** | **1. Rippe, obere BWS T2–T8** | Ggl. stellatum liegt dem Collum der 1. Rippe auf; Vasomotorik der oberen Extremität aus T2–T8 | **A** | 1. Rippe, T2–T8, TOS-Serie | **Horner-Syndrom** (Ptosis/Miosis/Anhidrose) → Arzt |
| S02 | Armbeschwerden diffus, nicht dermatomgerecht | obere BWS („T4-Syndrom") | sympathische Armversorgung T2–T8 | **B** | obere BWS segmental | |
| S03 | Karpaltunnel-Symptomatik, therapieresistent | **HWS, TOS, Pronator teres** | **Double Crush**: proximale Kompression macht das Axon distal anfälliger (gestörter axonaler Transport, reduzierte intraneurale Mikrozirkulation) | **B** | beide Strecken behandeln, nicht nur die auffälligere | Thenaratrophie → Arzt |
| S04 | Schmerz **entlang** des Nervenverlaufs, nicht am Engpass | Nervenhülle | **Nervenstammschmerz** über die Nervi nervorum — tief, ziehend, nicht dermatomgerecht | **A/B** | Nervengleitfähigkeit, beide möglichen Engstellen | |
| S05 | dorsaler Schulterschmerz, Außenrotation schwach | **N. suprascapularis** | Engpass an Incisura scapulae (Lig. transversum) oder Incisura spinoglenoidalis (auch Ganglionzyste) | **A** | Skapulaposition, Incisurae, Infraspinatus | rasche Atrophie → Bildgebung |
| S06 | Schulterschmerz ventral, Ausstrahlung Arm | **Triggerpunkt Infraspinatus** | myofasziale Referralzone, reproduzierbar | **B** | Infraspinatus, Skapula | |
| S07 | Ellenbogen-/Unterarmschwäche ohne Sensibilitätsausfall | **N. interosseus anterior** | Engpass am tendinösen Rand des Pronator teres, FDS-Arkade, Gantzer-Muskel | **A** | „OK-Zeichen" prüfen, Pronator, FDS | |
| S08 | Ulnaris-Symptomatik | **Sulcus ulnaris, Loge de Guyon, TOS, C8/T1** | mehrere mögliche Engstellen entlang eines Nervs | **A** | alle Strecken abgehen | |
| S09 | Schulter-Arm li + Kiefer + Belastungsabhängigkeit | **Herz T1–T5** | viszerosomatische Konvergenz | **A** | **keine Osteopathie vor kardialer Abklärung** | **Kardiale Ischämie** |

## D · Thorax · Rippen · Atmung

| id | Beschwerde | Mögliche Quelle | Mechanismus | Grad | Testkonsequenz | Rote Flagge |
|---|---|---|---|---|---|---|
| T01 | Rippenschmerz, Atemabhängigkeit | Rippengelenke, Zwerchfell | kostovertebral/kostotransversal; Zwerchfellansatz | **B** | Rippen 1–12, Zwerchfell, BWS | Trauma → Fraktur ausschließen |
| T02 | „Ich bekomme keine tiefe Luft" | **Zwerchfell, Inlet, TLÜ, Beckenboden** | TAP-Zylinder: Diaphragmen als Druckschleusen; alle vier Übergänge (Zink) | **B** | Zink-Muster, Zwerchfell, Inlet, Beckenboden | Dyspnoe in Ruhe, Ödeme → Arzt |
| T03 | interskapulärer Schmerz | **Ösophagus/Magen T3–T9** oder BWS | viszerosomatische Konvergenz vs. segmental | **B** | BWS segmental **und** Reflux-Anamnese | Nachtschmerz, Gewichtsverlust → Arzt |
| T04 | Bauchschmerz nach dem Essen + Zwerchfellbefund | **Lig. arcuatum medianum (MALS)** | das mediane Bogenband verbindet die Zwerchfellschenkel und kann den **Truncus coeliacus** komprimieren → postprandialer Schmerz | **A** (Entität) / **C** (osteopathische Beeinflussbarkeit) | Zwerchfell, Hiatusregion — bei Verdacht **Bildgebung** | Gewichtsverlust, Essensangst → Arzt |

## E · BWS · Viszerosomatik

> Die vollständige Segment→Organ-Matrix steht in `09`/`10`. Hier nur die Ketten, die darüber hinausgehen.

| id | Beschwerde | Mögliche Quelle | Mechanismus | Grad | Testkonsequenz | Rote Flagge |
|---|---|---|---|---|---|---|
| B01 | **T5–T9 restriktiv** | **Leber/Galle, Magen, Pankreas** | N. splanchnicus major (T5–T9) → Ggl. coeliacum — eine Leitung, drei Organe | **A** (Anatomie) / **B** (Kette) | Murphy, Rippenbogen, Organmobilität | |
| B02 | gürtelförmiger Rückenschmerz | **Pankreas T5–T11** | viszerosomatisch | **A** (Referral) | Anamnese, Labor | Nachtschmerz, Gewichtsverlust, Alkohol → **Arzt** |
| B03 | Flankenschmerz | **Niere T10–T12, Ureter T11–L2** | viszerosomatisch; Niere liegt dem Psoas auf | **A** | Psoas, QL, Nierenmobilität | Hämaturie, Fieber, Kolik → **Arzt** |

## F · LWS · Becken

| id | Beschwerde | Mögliche Quelle | Mechanismus | Grad | Testkonsequenz | Rote Flagge |
|---|---|---|---|---|---|---|
| L01 | **Leistenschmerz ohne Hüftbefund** | **untere LWS L4/L5** | N. sinuvertebralis; **L5-diskogener Schmerz wird in ~60% nicht-segmental** über den Grenzstrang zu L2 vermittelt → Leiste | **A** | untere LWS, Diskus, Grenzstrang-Region | |
| L02 | **Kreuz-, Hüft-, Leisten-, Gesäßschmerz** | **TLÜ T12–L1 (Maigne)** | Rr. dorsales T11–L1 (Nn. clunium sup.) + R. ventralis → Beckenkamm, Gesäß, Leiste, Unterbauch, Hoden/Labie; **bis zu 40%** der Kreuzschmerzen mitverursacht | **B** | **Kammpunkt nach Maigne** (7 cm lateral, hinterer Beckenkamm) | |
| L03 | Radikulärsymptomatik stärker als Bildbefund | **venöse Stauung** | intraneurales Ödem durch venöse Stase um Wurzel/Spinalganglion — **bildgebend oft stumm**; >50% von 46 Kadavern mit Foraminalvenen-Thrombose | **A** (Mechanismus) | Abflussstrecke: Zwerchfell, TLÜ, Abdomen, Becken | Cauda-Zeichen, progrediente Parese → **Notfall** |
| L04 | Schmerz breitet sich 2–3 Segmente aus | N. sinuvertebralis | auf- und absteigende Äste; jede Bandscheibe von ≥ 2 Höhen innerviert | **A** | Nachbarsegmente mituntersuchen | |
| L05 | ISG-Schmerz → Gesäß, dorsaler Oberschenkel | ISG-Kapsel/Bänder | **sklerotomale** Projektion — diffus, nicht dermatomgerecht | **B** | ISG, Ligg. sacrotuberale/-spinale | |
| L06 | Kreuzschmerz + Atem-/Beckenbodenbefund | **TAP-Pumpe** | Zwerchfell, Beckenboden, TrA und Multifidi ko-aktivieren vor Extremitätenbewegung; bei chronischem Kreuzschmerz verändertes Timing | **B** | Atemmuster, Beckenboden, TrA-Timing | |
| L07 | Kreuzschmerz + Verdauung/Zyklus | viszeral (Colon, Uterus) | viszerosomatisch L1–L2 / T10–L2 + S2–S4 | **B** | Organmobilität, Sakrum, Beckenboden | Blutung, Gewichtsverlust → Arzt |
| L08 | Gesäß-/Beinschmerz, Sitzen verschlimmert | **Piriformis / N. ischiadicus** | Engpass am Foramen infrapiriforme | **B** | Piriformis, Ischiokrurale, Sakrum | echte Radikulopathie ausschließen |
| L09 | Perineal-/Sitzbeinschmerz, Sitzen verschlimmert | **N. pudendus** | Engpass am Foramen ischiadicum majus, über dem Lig. sacrospinale, im **Alcock-Kanal** | **A** | Sakrotuberal/-spinal, Beckenboden, Alcock | Blasen-/Stuhlstörung → Arzt |

## G · Hüfte · Bein · Fuß

| id | Beschwerde | Mögliche Quelle | Mechanismus | Grad | Testkonsequenz | Rote Flagge |
|---|---|---|---|---|---|---|
| G01 | **Knieschmerz medial ohne Kniebefund** | **Hüfte** | **N. obturatorius (L2–L4)** versorgt Hüftkapsel anteromedial **und** mediale Knieseite → Hüftreiz wird als Knieschmerz wahrgenommen | **A** | **immer Hüfte mituntersuchen** | **Bei Jugendlichen: SCFE/Epiphyseolyse — Knieschmerz kann einziges Zeichen sein → Bildgebung** |
| G02 | brennender Schmerz lateraler Oberschenkel | **N. cutaneus femoris lat.** | **Meralgia paraesthetica** — Engpass am Leistenband, ca. 2 cm medial der SIAS | **A** | Leistenband, SIAS-Region, Beckenstellung, Gürtel/Kleidung | |
| G03 | Fußheberschwäche | **L5-Wurzel** **und/oder** **N. peroneus am Fibulaköpfchen** | **Double Crush** — belegte Fallserien mit gleichzeitiger L5-Radikulopathie und Peroneuskompression | **B** | **beide** Strecken: LWS **und** Fibulaköpfchen | akute komplette Parese → Arzt |
| G04 | Fersen-/Fußsohlenschmerz | **N. tibialis im Tarsaltunnel**, Plantarfaszie, L5–S2 | mehrere Ebenen | **B** | Tarsaltunnel, Plantarfaszie, LWS | |
| G05 | Wadenschmerz/-krampf bei Belastung, junge Sportler | **Poplitealarterien-Entrapment** | Kompression der A. poplitea durch den medialen Gastrocnemiuskopf | **A** (Entität) | Pulse unter Plantarflexion — bei Verdacht **Gefäßdiagnostik** | fehlende Pulse, Blässe → **Arzt** |
| G06 | einseitige Beinschwellung li | **May-Thurner** | die li V. iliaca communis wird zwischen re A. iliaca communis und LWS komprimiert | **A** | **keine Osteopathie — Thromboserisiko** | **DVT-Verdacht → sofort Arzt** |
| G07 | aufsteigende Kette: Fuß → Knie → Becken → LWS | Fußgewölbe, Beinachse | Bodenreaktionskraft, Kompensation | **B** | Vorlauftest/Hip-Drop positiv → Fußgelenke, Beinlänge | |
| G08 | Hüft-/Trochanterschmerz lateral | Bursa, TFL/Tractus, Glutealsehnen | Insertionstendinopathie, nicht „Bursitis" allein | **B** | Glutei, TFL, Beckenstabilität | |

## H · Abdomen · Urogenital

| id | Beschwerde | Mögliche Quelle | Mechanismus | Grad | Testkonsequenz | Rote Flagge |
|---|---|---|---|---|---|---|
| V01 | **periumbilikaler Schmerz** | **Hoden/Ovar T10–T11** | Gonade entsteht auf Nierenhöhe, Innervation wandert beim Deszensus mit | **A** | Anamnese gezielt | **Hodentorsion kann sich als Nabelschmerz zeigen → Notfall** |
| V02 | Flanke → Leiste → Hoden/Labie | **Ureter T11–L2** | viszerosomatisch, ipsilateral | **A** | — | **Kolik, Hämaturie → Arzt** |
| V03 | li Flankenschmerz, Hämaturie | **Nutcracker** (li V. renalis zwischen AMS und Aorta) | venöse Kompression | **A** | **keine Osteopathie** | **→ Arzt** |
| V04 | Blasen-, Zyklus-, Stuhlsymptomatik + Sakrumbefund | **S2–S4, Plexus hypogastricus inf.** | parasympathische Beckenebene | **B** | Sakrum, Beckenboden, Ligg. uterosacralia | |
| V05 | Reflux + BWS-Befund | **Ösophagus T3–T6, Hiatus, Vagus** | viszerosomatisch + mechanisch | **B** | Zwerchfell, Hiatus, obere BWS, OA | Dysphagie, Gewichtsverlust → Arzt |
| V06 | Narbe (Appendektomie, Sectio, Laparoskopie) | Narbe als fasziale Fixation | veränderte Zugverhältnisse, Adhäsionen | **C** | Narbenmobilität in alle Richtungen prüfen | |
| V07 | OA-Restriktion + GI-Beschwerden | **Vagus / Foramen jugulare** | parasympathisch bis Cannon-Böhm-Punkt | **B** | OA, Kondylen, subokzipital | |

## I · Systemisch

| id | Beschwerde | Mögliche Quelle | Mechanismus | Grad | Testkonsequenz | Rote Flagge |
|---|---|---|---|---|---|---|
| Y01 | Beschwerden > struktureller Befund | **Haltung/Typologie → Druck → Stauung** | TAP-Zylinder verzerrt → Zwerchfellamplitude ↓ → Druckgradient ↓ → venöse/lymphatische Kongestion → neurale Reizschwelle ↓ | **B** | Typologie, Atmung, Diaphragmen | |
| Y02 | Fernwirkung ohne segmentale Erklärung | **vertebrales Venensystem (Batson)** | klappenlos, bidirektional, 200–1000 ml, Schädelbasis bis Beckenboden, offen zu Azygos/Pfortader/Becken | **A** (Anatomie) / **C** (Einzelfall) | Diaphragmen, Abfluss zentral denken | |
| Y03 | mehrere Engstellen entlang eines Nervs | Double Crush + Nervenstammschmerz | s. `11` Kap. 5 | **B** | alle Strecken behandeln | |

---

## Bedienregeln für die Software

1. **Nie als Wand.** Maximal die 2–3 relevantesten Ketten, eingeklappt, mit Zähler. Der Rest bleibt Datenbank.
2. **Auslöser ist die Region oder das Symptom**, nicht der Befund allein — sonst poppt bei jedem Befund alles auf.
3. **Immer mit Grad.** A/B/C sichtbar.
4. **Rote Flaggen sind keine Ketten.** Sie unterbrechen und verweisen an den Arzt (K06, H06, S09, B02, B03, G01-SCFE, G05, G06, V01, V02, V03, L03-Cauda).
5. **Formulierung als Frage, nicht als Befund:** „Leistenschmerz ohne Hüftbefund — untere LWS geprüft?" statt „L5 ist die Ursache".

## Nächste Schritte
1. Sondre liest Grade, Formulierungen und besonders die **roten Flaggen** gegen.
2. Travell/Simons-Triggerpunktzonen als eigene Tabelle (`13`).
3. Sklerotomkarten (ISG, Hüfte, Schulter) ergänzen.
4. Kopplung an die Anamnese-Symptomliste (Richtung „Symptom → Kette").

## Quellen
Trigeminozervikaler Komplex: Front Neurol 2019; Watson. — Zervikogener Schwindel: J Clin Med 2022 (narrative review); Front Neurol 2025. — Sinuvertebralis/nicht-segmental: Eur Spine J 2021. — Venöse Stauung/Radikulopathie: Joint Bone Spine 2021. — Double Crush: Upton & McComas 1973; Manual Therapy 2011 (Delphi); Review 2025. — Maigne: Bull Fac Phys Ther 2021. — Obturatorius Hüfte→Knie: Clinical Anatomy 2018 (Sakamoto). — Meralgia/Pudendus/Suprascapularis/AIN: Radiol Res Pract 2012; Insights Imaging 2022; StatPearls. — Vaskuläre Kompressionssyndrome: J Vasc Surg 2023; Radiopaedia. — TAP/Zirkulation: Fossum, *Moving Tissue Fluids* & *The Venous System* (unsere Unterlagen).
