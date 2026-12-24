# APP 6: Universal Anything-to-Anything Integration & Transmission Hub

Lightweight, local-first integration fabric for Windows 11 (8 GB RAM friendly).
Connects software, AI systems (via MCP/APIs), files, folders, webhooks, and services.
Acts as the shared communication layer for APP 1–APP 5.

**Core**: Node-RED (visual event handling, routing, file watchers, dashboards) + MCP for AI + rclone for storage.

## Quick Start (Windows + Docker)

1. Make sure Docker Desktop is running.
2. Clone this repo:
   ```powershell
   git clone https://github.com/PAULMICKY9064/app6-integration-hub.git
   cd app6-integration-hub
   ```
3. Start the hub:
   ```powershell
   docker compose up -d
   ```
4. Open the control panel: http://localhost:1880
5. Import the example flow (see below) or build your own.

Data is persisted in the `nodered-data` volume.

## Shared Message Format

All components speak this JSON structure:

```json
{
  "subject": "app1.screenshot.created",
  "source": "app1",
  "timestamp": "2026-12-24T19:30:00Z",
  "correlation_id": "optional-uuid",
  "payload": {},
  "evidence": {},
  "meta": { "version": "1.0" }
}
```

**Subject naming**: `source.action.object` (lowercase, dots).  
Examples: `storage.file.appeared`, `app5.analysis.completed`, `app6.route.completed`.

See `docs/message-schema.md` for details.

## Example Core Flow

A file appears in a watched folder → message created → routed → processed → result written.

1. Create folders: `C:\APP6\Incoming` and `C:\APP6\Processed` (or edit the flow).
2. In Node-RED UI, go to Menu → Import → select `flows/example-file-watcher.json`.
3. Deploy.
4. Drop a file into Incoming and watch the debug/sidebar or Processed folder.

## Architecture (MVP)

```
[Listeners]          [Fabric / Router]         [Destinations]
File Watcher   ────▶
Webhook / HTTP ────▶   Node-RED Flows     ────▶  APP 5 / Processor
MCP Client     ────▶   + Message Router   ────▶  Folders / rclone
CLI / Events   ────▶   + Logs & Retry     ────▶  AI tools (MCP)
```

Fallback order: Native/MCP → API → File/CLI/Webhook → UI automation (last resort).

## Next Steps

- Connect real APP 1–5 by having them POST messages or drop files.
- Add MCP server nodes for local AI tools.
- Add a simple dashboard for enable/disable and kill switch (global context flag).
- Later: rclone mounts, basic credential nodes, OpenTelemetry.

## Security Notes

- Do not expose port 1880 to the internet without authentication.
- Store API keys in Node-RED credentials (encrypted).
- Use confirmation steps before any destructive action.
- Kill switch: `docker compose stop` or a dashboard toggle that sets a global `enabled=false`.

Built for 8 GB RAM. Node-RED alone is very light.
