# Lindebergs Profiling

Klinisches Profiling-Modul für Lindebergs OS (OST · PHY · TRA · VM).
Single-File-Prototyp (`index.html`), der später von den Programmierern in
Lindebergs OS integriert wird.

## Aufbau
- `index.html` — die App (Login, Patientenauswahl, Profiling, Persistenz)
- `content/` — die 65 klinischen Datenbanken (Markdown), Quelle für die
  Katalog-Tabellen in Supabase. **Nicht öffentlich ausgeliefert** (`.vercelignore`).
- `serve.py` — lokaler Dev-Server für Tests

## Backend
Gemeinsame Supabase-Datenbank mit dem Anamnese-Modul (Lindebergs OS Database):
- Login als Therapeut:in → Patient wählen → Profiling, versioniert je Abteilung/Zeit
- Anamnese-Daten des Patienten fließen ins Profiling (read-only)

## Deploy
`~/Desktop/Lindebergs Profiling — Code hochladen.command` doppelklicken →
pusht zu GitHub → Vercel baut automatisch (`lb-profiling.vercel.app`).
