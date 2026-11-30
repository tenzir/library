---
title: CIM processes from AppLocker
type: change
authors:
  - zedoraps
created: 2026-11-30T10:28:30.267319Z
---

AppLocker decisions on executables reach the CIM Endpoint Processes data model with `action` `allowed` or `blocked`. `process_hash` and `parent_process_hash` leave out hashes of an unnamed algorithm, such as the Authenticode hashes of AppLocker, which are no file hashes.
