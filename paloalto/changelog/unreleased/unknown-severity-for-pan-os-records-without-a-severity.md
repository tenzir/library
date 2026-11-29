---
title: Unknown severity for PAN-OS records without a severity
type: change
authors:
  - zedoraps
created: 2026-11-29T11:41:31.396099Z
---

Records of log types without a severity column, such as Traffic, Decryption, Config, and Authentication, get `severity_id` 0 (Unknown) instead of 1 (Informational).
