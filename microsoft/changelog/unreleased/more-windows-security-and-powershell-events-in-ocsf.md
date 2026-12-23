---
title: More Windows Security and PowerShell events in OCSF
type: feature
authors:
  - tobim
prs:
  - 311
created: 2026-12-23T16:09:05.605304Z
---

More Windows events map to OCSF:

- Security 4627 (group membership information) to Authorize Session with the Assign Groups activity, with the group SIDs in `groups`.
- Security 4703 (a user right was adjusted) to Entity Management with the Update activity on the access token, with the enabled and disabled privileges in `entity.data`.
- Security 5447 (a Windows Filtering Platform filter was changed) to Entity Management with the Create or Delete activity on the filter.
- Security 4658 (the handle to an object was closed) to Windows Resource Activity with the `Close` activity and the handle ID in `win_resource.uid`.
- Windows PowerShell 800 (pipeline execution details) to Script Activity, with the command line of the pipeline in `script.script_content`.

Each source record stays one event, also when Windows splits a long group list over several records or when one record enables some privileges and disables others. For NXLog Community Edition, which drops the inserts of the classic Windows PowerShell log, the adapter rebuilds them from the English message.
