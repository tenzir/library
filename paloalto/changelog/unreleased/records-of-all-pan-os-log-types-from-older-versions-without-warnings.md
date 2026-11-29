---
title: Records of all PAN-OS log types from older versions without warnings
type: bugfix
authors:
  - zedoraps
created: 2026-11-27T16:54:35.657654Z
---

Records of every log type with fewer columns than the current layout, such as the 120 and 121 Threat columns of PAN-OS 10.1 and 10.2, the 26 IP-Tag columns of PAN-OS 10.0, or the 36 GlobalProtect columns of PAN-OS 9.1, parse without a `csv parser found too few values` warning. Records shorter than the oldest documented layout of their log type keep the warning, such as Threat records with fewer than the 75 columns of PAN-OS 8.1.
