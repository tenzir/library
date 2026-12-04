---
title: Unused Windows fallback fields stay in unmapped
type: change
authors:
  - zedoraps
created: 2026-12-04T23:00:00.000000Z
---

When a Windows event mapping takes a value from a preferred field, a fallback field with a different value stays in `unmapped` instead of being dropped. This covers the positional `param` fields of Application Error events, the NXLog task and execution IDs, the Code Integrity fields with spaces in their names, `ObjectValueName` next to `AttributeLDAPDisplayName`, `TargetDomainName` next to the realm of a Kerberos service ticket user, the package name fields of security package loads, and the rights lists of user rights events. Fallback fields that the mapping took, that repeat the mapped value, or that are null still leave the record.
