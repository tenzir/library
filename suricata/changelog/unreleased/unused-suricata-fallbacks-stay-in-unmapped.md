---
title: Unused Suricata fallback fields stay in unmapped
type: change
authors:
  - zedoraps
created: 2026-12-04T23:00:00.000000Z
---

When the OCSF mapping takes a value from a preferred field, the unused fallback stays in `unmapped` instead of being dropped:

- `rdp.client.capabilities` next to `rdp.server_supports`
- `mqtt.disconnect.reason_code` next to `mqtt.connack.return_code`
- `sip.response_line` next to `sip.request_line`
