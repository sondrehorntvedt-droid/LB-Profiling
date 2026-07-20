# Autonomes Nervensystem — Segment · Plexus · Organ · Gefäß (ENTWURF zum Gegenlesen)

> **Zweck:** die anatomische Grundlage dafür, dass die Software aus einem **parietalen Befund** eine **viszerale Testindikation** ableiten kann — und umgekehrt aus einem Organbefund die zu erwartende **segmentale und periphere Projektion**.
> **Verhältnis zu `09_Viszerosomatische_Reflexe.md`:** 09 ist die kurze Nachschlagetabelle für den Alltag. **10 (diese Datei) ist die Tiefe darunter**: Bahnverlauf, Ganglien, Plexus, Gefäße, Sonderwege. 09 wird aus 10 abgeleitet.
> **Status: DRAFT** — Segmenthöhen sind in der Literatur nicht überall deckungsgleich (s. „Streubreite" unten). Sondre liest gegen, bevor produktiv.

---

## 0. Wie diese Datenbank zu lesen ist

Drei Aussagen sind sauber zu trennen — die Software muss sie ebenfalls trennen:

| Aussage | Beispiel | Belastbarkeit |
|---|---|---|
| **Anatomie** | N. phrenicus entspringt C3–C5 | gesichert |
| **Projektion / Referral** | Leberkapsel-Reiz → Schmerz re Schulter | gesichert, klinisch reproduzierbar |
| **Osteopathische Kette** | Leberkapsel-Spannung unterhält HWS-Dysfunktion | **plausibel, Evidenz C** — als Hypothese führen, nicht als Befund |

**Regel für die App:** Ein Treffer erzeugt eine **Testindikation** („dieses Organ mit ansehen"), nie eine Diagnose. Rote Flaggen laufen über Safety/Basis, niemals über diese Tabelle.

### Streubreite der Segmentangaben
Lehrbücher differieren um 1–2 Segmente (z. B. Leber T5–T9 vs. T6–T10). Diese Datenbank nutzt **bewusst großzügige Bereiche** und gewichtet in der App nach **Überlappungsstärke** — ein einzelnes Randsegment ist kein Signal.

---

## 1. Sympathikus — Bauplan

**Ursprung:** Nucleus intermediolateralis, **T1–L2(L3)** — das thorakolumbale System. Kein Sympathikus entspringt zervikal oder sakral; Hals, Arm und Bein werden über den **Grenzstrang** von thorakalen Segmenten aus mitversorgt. *Das ist der Grund, warum eine BWS-Dysfunktion Hand oder Fuß beeinflussen kann.*

**Weg:** Vorderwurzel → R. communicans albus → **Grenzstrang** → entweder Umschaltung dort (→ R. communicans griseus → Spinalnerv → Gefäße/Haut/Schweißdrüsen) **oder** Durchtritt ohne Umschaltung → **N. splanchnicus** → **prävertebrales Ganglion** → Organ.

### 1.1 Nn. splanchnici → prävertebrale Ganglien

| Nerv | Segmente | Ganglion / Plexus | Versorgt |
|---|---|---|---|
| **N. splanchnicus major** | **T5–T9(T10)** | Ganglion coeliacum | Magen, Leber, Galle, Milz, Pankreas, Duodenum, prox. Dünndarm |
| **N. splanchnicus minor** | **T10–T11** | Ganglion aorticorenale / mesentericum sup. | Niere, NN, distaler Dünndarm, prox. Colon |
| **N. splanchnicus imus** | **T12** | Plexus renalis | Niere, Ureter |
| **Nn. splanchnici lumbales** | **L1–L2(L3)** | Ggl. mesentericum inf. · Plexus hypogastricus sup. | distales Colon, Beckenorgane |
| **Nn. splanchnici sacrales** | sakraler Grenzstrang | Plexus hypogastricus inf. | Rektum, Blase, Genitale |

> **Merksatz für die Routine:** der **N. splanchnicus major (T5–T9)** ist genau Sondres Beispiel. Eine Restriktion T5–T9 sitzt auf der Hauptleitung zum **Ganglion coeliacum** — also zu Leber, Galle und Magen gleichzeitig.

### 1.2 Zervikale Ganglien — der osteopathisch wichtigste Teil

| Ganglion | Höhe | Versorgt | Osteopathischer Zugang / Bezug |
|---|---|---|---|
| **Ggl. cervicale superius** | C1–C4, vor Proc. transversi | Auge (M. dilatator pupillae), Tränen-/Speicheldrüsen, Gefäße Kopf, Plexus caroticus | OA/C2, subokzipitale Spannung; Bezug Kopfschmerz/Migräne |
| **Ggl. cervicale medium** | ~C6 | Schilddrüse, Herz (Nn. cardiaci) | CTÜ, Schilddrüsenregion |
| **Ggl. cervicothoracicum (stellatum)** | **C7–T1, direkt auf dem Collum der 1. Rippe** | Kopf, **obere Extremität**, Herz | **1. Rippe, CTÜ, TOS** — anatomisch der stärkste Hebel im oberen Quadranten |

> **Das Stellatum liegt der 1. Rippe auf.** Damit hat der TOS-Bereich nicht nur eine mechanische (A./V. subclavia, Plexus brachialis), sondern auch eine **vegetative** Dimension: Vasomotorik und Sudomotorik der ganzen oberen Extremität. Ausfall → **Horner-Syndrom** (Ptosis, Miosis, Enophthalmus, Anhidrose) — das ist eine **rote Flagge**, nicht ein osteopathischer Befund.

---

## 2. Parasympathikus — Bauplan

**Kraniosakral.**

| Ebene | Nerv | Reicht bis | Osteopathischer Bezug |
|---|---|---|---|
| Hirnstamm | **N. vagus (X)** | Herz, Lunge, GI **bis zum Cannon-Böhm-Punkt** (li Colonflexur / mittleres Colon transversum) | **Foramen jugulare**, OA/C0–C1, Kondylenkompression, subokzipitaler Hypertonus |
| Hirnstamm | III (Ggl. ciliare) · VII (Ggl. pterygopalatinum, submandibulare) · IX (Ggl. oticum) | Auge, Drüsen, Speicheldrüsen | kraniell, Viszerokranium |
| **S2–S4** | **Nn. splanchnici pelvici** | distales Colon, Rektum, Blase, Genitale | **Sakrum, Beckenboden, Ligg. uterosacralia** |

> **Zwei Zugänge, ein System:** OA oben, Sakrum unten. Das ist die anatomische Begründung des **Core Link** — nicht nur ein duraler, sondern auch ein vegetativer Zusammenhang.

---

## 3. Organ-Matrix — Sympathikus · Plexus · Parasympathikus · Projektion

| Organ | Sympathisch | Splanchnicus / Plexus | Parasympathisch | Schmerzprojektion | Seite |
|---|---|---|---|---|---|
| **Herz** | T1–T5(T6) | Plexus cardiacus (Ggl. cerv. + T-Ganglien) | Vagus | li Arm ulnar, Kiefer, epigastrisch, interskapulär | li |
| **Lunge / Bronchien** | T2–T7 | Plexus pulmonalis | Vagus | obere BWS, Schulter | bds |
| **Ösophagus** | T3–T6 | Plexus oesophageus | Vagus | retrosternal, interskapulär | bds |
| **Magen** | **T5–T9** | major → coeliacum | Vagus | epigastrisch, **li Schulterblatt** | li |
| **Leber / Galle** | **T5–T10** | major → coeliacum | Vagus | **re Schulterblatt, re Schulter (phrenisch)** | re |
| **Duodenum** | T6–T9 | major → coeliacum | Vagus | epigastrisch, re paravertebral | re |
| **Pankreas** | T5–T11 | major → coeliacum | Vagus | **gürtelförmig, mittiger Rücken** | bds |
| **Milz** | T6–T8 | major → coeliacum | Vagus | **li Schulter (Kehr)** | li |
| **Nebenniere** | **T8–T11, präganglionär direkt** | major/minor, **keine Umschaltung** | — | diffus, Flanke | bds |
| **Niere** | T10–T12 | minor/imus → Plexus renalis | Vagus | Flanke, Leiste | bds |
| **Ureter** | T11–L2 | Plexus renalis/hypogastr. | S2–S4 | **Flanke → Leiste → Hoden/Labie** | ipsilateral |
| **Dünndarm** | T8–T10 | minor → mesentericum sup. | Vagus | periumbilikal | bds |
| **Colon asc. / transv.** | T10–L1 | mesentericum sup. | **Vagus** (bis Cannon-Böhm) | periumbilikal → re Unterbauch | re |
| **Colon desc. / Sigma / Rektum** | L1–L2 | lumbales → mesentericum inf. | **S2–S4** | li Unterbauch, Sakral | li |
| **Blase** | T11–L2 | hypogastricus inf. | **S2–S4** | suprapubisch, Sakral | bds |
| **Uterus** | T10–L2 | hypogastricus inf. | S2–S4 | LWS/Sakral, Leiste | bds |
| **Ovar / Hoden** | **T10–T11** | Plexus ovaricus/testicularis | — | **periumbilikal** (folgt dem Gonadendeszensus) | ipsilateral |
| **Prostata** | T11–L2 | hypogastricus inf. | S2–S4 | perineal, Sakral | bds |

> **Warum Hoden auf T10 projiziert:** die Gonade entsteht auf Nierenhöhe und wandert ab — die Innervation wandert mit. **Klinisch scharf:** eine Hodentorsion kann sich als **Nabelschmerz** zeigen. Das gehört in die Safety-Logik, nicht hierher.

---

## 4. Gefäße — Vasomotorik

| Zielgebiet | Sympathische Segmente | Weg | Klinischer Bezug |
|---|---|---|---|
| **Kopf** | T1–T4 | Grenzstrang → Ggl. cerv. sup. → Plexus caroticus | Migräne, Horner |
| **Obere Extremität** | **T2–T8** | → Ggl. stellatum → Plexus brachialis | **Raynaud, CRPS, kalte Hand** — Bezug 1. Rippe/TOS |
| **Herzkranzgefäße** | T1–T5 | Plexus cardiacus | Angina, „Th4-Syndrom" |
| **Bauchorgane** | T5–L2 | Splanchnici → prävertebrale Ganglien | Splanchnikusgebiet als Blutspeicher |
| **Untere Extremität** | T10–L2 | lumbaler Grenzstrang | kalter Fuß, Durchblutung |

> **Wichtig für die Osteopathie:** die Vasomotorik der Hand kommt aus der **mittleren/oberen BWS**, nicht aus der HWS. Eine kalte, livide Hand rechtfertigt einen Blick auf T2–T8 und die 1. Rippe — nicht nur auf den Karpaltunnel.

---

## 5. Sonderweg N. phrenicus — Sondres Kette, anatomisch geprüft

**Was gesichert ist:**
1. **N. phrenicus = C3, C4, C5.** Motorisch und sensibel für das Zwerchfell.
2. Er führt **sensible Afferenzen** von Pericard, mediastinaler Pleura und dem **subdiaphragmalen Peritoneum über Leber, Galle und Milz**.
3. Die **Glisson-Kapsel** ist sensibel innerviert. Dehnung (Stauung, Hepatomegalie, Entzündung, Raumforderung) erzeugt über phrenische Afferenzen Schmerz, der auf das **C3–C5-Dermatom** projiziert: **rechte Schulter, Trapeziusrand, seitlicher Hals**. Links analog die Milz (**Kehr-Zeichen**).
4. **N. subclavius = C5** (aus dem Truncus superior), innerviert den M. subclavius.
5. **Verbindung:** Der **N. phrenicus accessorius** entspringt in Studien **in ~60% der Fälle aus dem N. subclavius** und schließt sich dem Phrenicus an. Die Verbindung, die du beschreibst, **existiert also und ist gut belegt**.

**Eine Korrektur zur Richtung:** Du hast es als Ast *des Phrenicus zum Subclavius* beschrieben. Anatomisch ist es umgekehrt — der Ast läuft **vom N. subclavius zum Phrenicus** (deshalb „akzessorischer Phrenicus"). Für die klinische Kette ändert das wenig, weil beide C5 teilen und über diesen Ast verbunden sind; für die Argumentation gegenüber Ärzten und in der Doku ist die richtige Richtung aber wichtig.

**Die Kette, sauber formuliert:**

```
Leberkapsel (Glisson) gedehnt
   └─ phrenische Afferenz ─→ C3–C5
        ├─→ Referral: re Schulter / Trapezius / Hals   [gesichert]
        └─→ segmentale Facilitation C3–C5              [Evidenz C]
              └─ M. subclavius (C5, via N. subclavius / Ast zum Phrenicus)
                   └─ kostoklavikulärer Raum verengt
                        └─ „Scherenwirkung" auf A./V. subclavia + Plexus brachialis
                             └─ Arm: Schwere, Kälte, Parästhesie, Ermüdung
```

**Ehrliche Einordnung:** Schritt 1–2 sind gesichert. Ab der segmentalen Facilitation ist es eine **klinische Hypothese (Evidenz C)** — plausibel, anatomisch begründbar, aber nicht durch Studien belegt. Die App führt sie als Hypothese, nicht als Befund. Genau so gehört sie auch in die Patientenkommunikation.

**Testkonsequenz:** Bei TOS-Symptomatik **rechts** ohne überzeugenden mechanischen Befund → **Leber/Galle mit ansehen** (Murphy, Rippenbogen re, Lebermobilität, Zwerchfell re). Bei TOS **links** analog Milz/Magen. Umgekehrt: bei Leberbefund die 1. Rippe, den M. subclavius und den kostoklavikulären Raum prüfen.

---

## 6. Weitere klinisch dichte Verknüpfungen

| Beobachtung | Anatomische Brücke | Testkonsequenz |
|---|---|---|
| **OA-Restriktion + GI-Beschwerden** | Vagus durch das Foramen jugulare; OA/Kondylen | Vagus-Ebene: OA, Kondylenkompression, subokzipital |
| **1. Rippe + kalte/schwere Hand** | Ggl. stellatum auf dem Collum der 1. Rippe | 1. Rippe, T2–T8, TOS-Serie |
| **T4-Region + diffuse Armbeschwerden** | „Th4-Syndrom", sympathische Armversorgung T2–T8 | obere BWS segmental |
| **Sakrumtorsion + Blase/Zyklus/Obstipation** | S2–S4 parasympathisch, Plexus hypogastricus inf. | Sakrum, Beckenboden, Ligg. uterosacralia |
| **Psoas-Hypertonus + Nierenbefund** | Niere liegt dem Psoas auf; T10–T12 | Psoas, QL, Nierenmobilität |
| **li Schulter akut + Trauma** | Kehr-Zeichen (Milzruptur, phrenisch) | **rote Flagge — Safety, nicht Osteopathie** |
| **Zwerchfell + Reflux + BWS** | Ösophagus T3–T6, Hiatus, Vagus | Zwerchfell, TLÜ, obere BWS |

---

## 7. Was die Software daraus macht

1. **Aufsteigend (parietal → viszeral):** Segmentbefund aus der Routine → Organindikation, gewichtet nach Überlappung. *Implementiert (`ANS`, `viszHinweise()`).*
2. **Absteigend (Anamnese/viszeral → parietal):** Symptom oder Organbefund → zu erwartende Segmente und Referral-Zonen → gezielt dort nachsehen. *Nächster Schritt.*
3. **Quer (Sonderwege):** Phrenicus, Stellatum, Vagus — Ketten, die nicht über die einfache Segmenttabelle laufen. *Als eigene Regeln.*
4. **Bestätigungsebenen:** Chapman-Punkte (→ `07`), Anamnese, VM/Labor. Zwei unabhängige Ebenen + Segment = starker Hinweis; nur eine = beobachten.

## 8. Nächste Schritte
1. Sondre prüft **Segmenthöhen, Seitenangaben und die Formulierung der Evidenzgrade**.
2. Chapman-Punkte je Organ aus `07` gegen diese Matrix legen — Abweichungen klären.
3. Absteigende Richtung (Punkt 7.2) in die App.
4. Später: Kopplung an VM/Labor (Leberwerte stützen den viszeralen Verdacht) und an die Anamnese-Symptomliste.

## Quellen
- Phrenicus, Verlauf und Afferenzen · akzessorischer Phrenicus aus dem N. subclavius (~60%): StatPearls „Anatomy, Thorax, Phrenic Nerves"; Ann Thorac Surg, „Surgical Anatomy of the Accessory Phrenic Nerve".
- Glisson-Kapsel, Referral C3–C5: systematischer Review „Influence of the phrenic nerve in shoulder pain".
- Splanchnici, prävertebrale Ganglien, Cannon-Böhm-Punkt, Ggl. stellatum: Standardanatomie (Netter/Schünke/Gray) — von Sondre gegenzulesen.
- Viszerosomatik/Chapman: Beal · Chapman/Owens (→ `Referenz/Advisory_Board.md`).
