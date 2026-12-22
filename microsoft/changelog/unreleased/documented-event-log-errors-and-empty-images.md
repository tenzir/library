---
title: Documented event log errors and empty process images
type: bugfix
authors:
  - zedoraps
created: 2026-12-22T14:11:29Z
---

`microsoft::windows::ocsf::normalize` handles two cases without warnings:

- Event 1108 takes `status_code` from the error code under `UserData`, where Windows writes it. Event 1100 carries no data.
- Process creations (Sysmon 1 and Security 4688) with an empty image or parent image keep the process and leave out its file.
