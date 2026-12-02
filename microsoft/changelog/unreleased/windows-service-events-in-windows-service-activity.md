---
title: Windows service events in Windows Service Activity
type: change
authors:
  - zedoraps
created: 2026-12-02T09:00:00.000000Z
---

Service Control Manager events map to Windows Service Activity instead of Application Lifecycle:

- State changes 7036 take their activity from the language-independent state code: Start, Stop, Pause, or Other with the state text for pending states.
- Terminations 7031 and 7034 and errors 7023 are failed stops, failures to start 7000 failed starts. These events name no actor, since the service control manager only reports them.
- `win_service.name` holds the service key name, such as `Spooler`, and `win_service.labels` the display name.
- Start type changes 7040 keep an unknown start type as Windows writes it.
