---
title: PAN-OS URL status from the HTTP response code
type: change
authors:
  - zedoraps
created: 2026-11-29T01:01:29.355809Z
---

PAN-OS URL Filtering events that the firewall did not block now take `status_id` from the HTTP response code: Success for 1xx to 3xx and Failure for 4xx and 5xx.
