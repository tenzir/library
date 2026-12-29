---
title: Fix lost error codes and empty files in Windows events
type: bugfix
authors:
  - zedoraps
created: 2026-12-22T14:11:29Z
---

`microsoft::windows::ocsf::normalize` now handles these events correctly and without warnings:

- Event 1108, which reports that Windows failed to log an event, keeps its error code in `status_code`. Previously, `status_code` was empty.
- Process creations (Sysmon 1 and Security 4688) without the path of the program or its parent no longer contain a `file` with an empty name and path.
