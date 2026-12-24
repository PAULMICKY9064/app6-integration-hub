# Shared Message Schema

All messages flowing through APP 6 must follow this structure so APP 1–5 and connectors stay compatible.

```json
{
  "subject": "storage.file.appeared",
  "source": "app6.watcher",
  "timestamp": "2026-12-24T19:30:00Z",
  "correlation_id": "uuid-optional",
  "payload": {
    "path": "C:\\APP6\\Incoming\\example.txt",
    "filename": "example.txt"
  },
  "evidence": {
    "method": "file_watcher",
    "confidence": 1.0
  },
  "meta": {
    "version": "1.0",
    "priority": "normal"
  }
}
```

## Subject Convention

`appN.action.object` or `domain.action.object`

- app1.screenshot.created
- app2.document.collected
- app5.analysis.completed
- storage.file.appeared
- ai.mcp.tool.result

Use lowercase and dots. This makes routing with Node-RED Switch nodes simple.
