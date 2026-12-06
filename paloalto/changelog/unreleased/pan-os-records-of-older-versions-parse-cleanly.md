---
title: PAN-OS records of older versions parse cleanly
type: bugfix
authors:
  - zedoraps
created: 2026-11-27T16:54:35.657654Z
---

PAN-OS records of older layouts and with backslashes now parse into the right columns:

- Records of every log type with fewer columns than the current layout parse without a `csv parser found too few values` warning, down to the oldest documented layout.
- User-ID records of PAN-OS 10.0 and GlobalProtect records of PAN-OS 9.1 keep their values in the right fields.
- Backslashes stay literal, so users such as `example\tom` split into domain and name, and a `\"` no longer ends a column early.
