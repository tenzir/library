---
title: Windows and Entra ID OCSF activities and outcomes
type: change
authors:
  - zedoraps
created: 2026-11-29T21:43:26.328744Z
---

Some Windows and Entra ID events change their OCSF activity, status, or details:

- DNS-Client 3008 and Sysmon 22 report a name without records of the queried type (`QueryStatus` 9501) as `rcode_id` 0 NoError with status Success instead of Failure.
