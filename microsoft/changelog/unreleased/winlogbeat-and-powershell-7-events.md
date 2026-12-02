---
title: Winlogbeat and PowerShell 7 events
type: bugfix
authors:
  - zedoraps
created: 2026-12-02T09:00:00.000000Z
---

Winlogbeat and PowerShell 7 events map like natively collected Windows PowerShell events:

- Winlogbeat events without the event XML keep the data of Remote Desktop Services sessions and AppLocker decisions.
- `host.name` stays in `unmapped`, because Winlogbeat sets it to the computer of a forwarded event, and forwarded events have no logger device.
- WEC bookmark events (EventForwarder 111) map without warnings.
- PowerShell 7 events 4100 to 4106 map like those of Windows PowerShell.
- Object access 4663 and registry value changes 4657 without a process name map without warnings.
