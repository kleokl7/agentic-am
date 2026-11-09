# Task app map — app ID ↔ board task

**Grep-only. Never load this file in full.** It links each task in the secondary task app to its line on the board, because `Tasks.md` carries no app IDs. Rules → `System/Task app.md`. It stays empty while the module is `status: off`.

- Find a task's ID: `grep -n "<words from the title>" "System/Task app map.md"`
- Find an ID's task: `grep -n "<id>" "System/Task app map.md"`
- Add rows at the bottom, under a line that names the run (`Added by the YYYY-MM-DD HH:MM sync, N tasks:`).
- A closure, a retitle or a reopen is a dated line below the tables (`Closed in the app, YYYY-MM-DD: <ids>`). Rows are history: nothing needs pruning, since no run loads the file.

## ID map

| App ID | Section | Task |
|---|---|---|
