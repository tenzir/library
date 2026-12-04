---
title: Kunai kernel symbol stays in unmapped
type: change
authors:
  - zedoraps
created: 2026-12-04T19:40:37.035679Z
---

When a loaded BPF program has a name, its kernel symbol `ksym` stays under `unmapped` instead of disappearing.
