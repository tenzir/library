---
title: User-ID records from PAN-OS 10.0
type: bugfix
authors:
  - zedoraps
created: 2026-11-29T11:36:26.149016Z
---

User-ID records in the 35-column layout of PAN-OS 10.0, which has two unused columns before the user group flags, keep the user group flags, the user by source, and the high-resolution timestamp in their fields instead of shifting them into the following columns.
