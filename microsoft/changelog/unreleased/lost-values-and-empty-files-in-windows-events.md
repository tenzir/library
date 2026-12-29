---
title: Fix lost values and empty files in Windows events
type: bugfix
authors:
  - zedoraps
created: 2026-12-22T14:11:29Z
---

`microsoft::windows::ocsf::normalize` now handles these events correctly and without warnings:

- Events 1107 and 1108, which report that Windows failed to log an event, keep their error code in `status_code`. Previously, `status_code` was empty.
- Event 4956, a change of the active Windows Firewall profile, keeps the name of the profile.
- Process creations (Sysmon 1 and Security 4688) without the path of the program or its parent no longer contain a `file` with an empty name and path.
