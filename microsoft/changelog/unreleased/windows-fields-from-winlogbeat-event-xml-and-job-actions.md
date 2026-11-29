---
title: Windows fields from Winlogbeat event XML and job actions
type: change
authors:
  - zedoraps
created: 2026-11-26T09:11:29.011936Z
---

Some Windows fields change:

- Winlogbeat events with `include_xml: true` come from their event XML, like natively collected events. `metadata.log_level` changes from Winlogbeat's level text, such as `information`, to the numeric Windows level, such as `4`. Task and opcode in `unmapped` become numbers, and Winlogbeat fields that repeat the XML leave `unmapped`.
- Scheduled tasks 4698–4702 report each Exec action as a job action in `job.job_actions`, with its working directory, instead of the deprecated `job.cmd_line`.
- Directory object operations 4662 identify the object by its GUID in `entity.uid`, like 5136 and 5137, instead of naming it `%{…}` in `entity.name`.
- Sysmon driver loads 6 omit the actor instead of reporting an empty one.
- Events whose mapping sets no severity take it from the Windows level: Critical is Critical, Error is Medium, and Warning is Low.
- Service Control Manager errors of 7000 and 7023 map their Win32 error code to `status_code`, such as `2` for `%%2`, and the English text of common codes to `status_detail`.
- Service state changes 7036 identify the service by its key name in `win_service.name`, such as `Spooler`.
- Microsoft Defender events keep `Product Name` in `unmapped`.
