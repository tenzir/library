---
title: AppLocker and App Control decisions
type: change
authors:
  - zedoraps
created: 2026-12-02T09:00:00.000000Z
---

AppLocker and App Control decisions report the policy decision as `action_id` and `disposition_id` instead of a fixed `status_detail`: allowed files are Allowed, blocked files Denied and Blocked, and audited files Allowed and Detected.

- AppLocker maps by its rule collection: executables to Process Activity Launch, DLLs to Module Activity Load, and scripts to Script Activity Execute. Windows Installer files stay Application Lifecycle.
- AppLocker `FileHash` is an Authenticode hash and maps as an Other hash named `FileHash`.
- Code Integrity policy activations 3099 map to Device Config State Change, Log, with the policy in `policy`. The policy ID and the hashes of App Control decisions stay in `unmapped`.
- AppLocker policy applications 8001 have activity Log instead of Unknown.
