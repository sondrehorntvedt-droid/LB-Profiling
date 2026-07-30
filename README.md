# Lindebergs Profiling

Klinisches Profiling-Modul für Lindebergs OS (OST · PHY · TRA · VM).
**Interaktives Mockup** (`index.html`, kein Login) — Referenz für Inhalt und UX;
die Programmierer bauen daraus das echte Modul. → **`HANDOFF_PROGRAMMIERER.md`**

## Aufbau
- `index.html` — das Mockup (Design + alle Tests/Abläufe, Demo-Daten inline)
- `content/` — die 65 klinischen Datenbanken (Markdown), Quelle für die
  Katalog-Tabellen in Supabase. **Nicht öffentlich ausgeliefert** (`.vercelignore`).
- `serve.py` — lokaler Server zum Anschauen

## Datenmodell (Spec)
In Supabase angelegt (gemeinsame DB mit dem Anamnese-Modul): `patients`,
`profiling_befund` (versioniert je Abteilung/Zeit), `profiling_katalog_versionen`,
RLS. Details in **`HANDOFF_PROGRAMMIERER.md`**.

## Deploy
`~/Desktop/Lindebergs Profiling — Code hochladen.command` doppelklicken →
pusht zu GitHub → Vercel baut automatisch (`lb-profiling.vercel.app`).
