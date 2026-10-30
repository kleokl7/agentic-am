# Inbox

Capture for tasks and context outside meeting notes. Group under `# Header` lines (one per client, or a topic); put loose items as bullets. `process inbox` reads this, direct-writes your own tasks to `/Tasks.md` (and to the task app when `System/Task app.md` says `status: on`), routes the rest, and appends `✅ ADDED` to each bullet it wrote. Processed bullets clear only on an explicit `clear inbox`.

<!-- Example:
# Acme Protocol
- Dana asked for a usage-metrics recap before Friday
-->
