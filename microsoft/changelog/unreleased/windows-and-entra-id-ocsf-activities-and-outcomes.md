---
title: Windows and Entra ID OCSF activities and outcomes
type: change
authors:
  - zedoraps
created: 2026-11-29T21:43:26.328744Z
---

Some Windows and Entra ID events change their OCSF activity, status, or details:

- DNS-Client 3008 and Sysmon 22 report a name without records of the queried type (`QueryStatus` 9501) as `rcode_id` 0 NoError with status Success instead of Failure.
- Entra ID directory audits keep their `result` in `unmapped.result`, so that a timeout stays apart from a failure. Both remain status Failure.
- Object access 4663 on a file or registry key takes its activity from a single access right, such as Delete for `DELETE`, Update or Modify for `WriteData`, and Set Security for `WRITE_DAC`. Other combinations stay Other, named by their access rights instead of `Access`. The rights move to `unmapped.access_list` as a list.
- Microsoft Defender 1117 maps the action it took to `action_id`: Quarantine, Remove, and Block are Denied, Clean is Modified, Allow is Allowed, and No Action is Observed. Detections 1116 are Observed with disposition Detected instead of No Action.
- Failed NTLM validations 4776 and Kerberos events 4768, 4769, and 4771 name the reason for their error code in `status_detail`, such as `Pre-authentication information was invalid` for `0x18`. NTLM uses the texts of Microsoft's documentation for 4776, Kerberos those of RFC 4120. `status_code` keeps the code.
- Kerberos pre-authentication failures 4771 have activity Preauth instead of Authentication Ticket.
- Network share access 5140 names its activity `Tree Connect` instead of `Share Access`.
- AppLocker policy application 8001 has activity Log instead of Unknown.
- Entra ID sign-ins with the error codes that Microsoft names an interrupt (50072, 50074, 50125, 50140, and 50199) have status Other with `status` `Interrupted` instead of Failure. `status_code` keeps the code.
- `severity_id` comes only from a severity or level that the source states. Windows events take it from their level, also for failed logons, Defender protection changes, attack surface reduction rules, App Control, and cleared logs, which had fixed severities: Critical is Critical, Error is Medium, Warning is Low, and Information and Verbose are Informational. Defender threats without a threat severity also take the Windows level. Log Always, the level of most Security events, and Entra ID and Intune events without a severity or risk level are Unknown instead of Informational, and failed sign-ins and directory audits no longer raise it to Low.
- Object access 4663 and registry value changes 4657 without a process name or value types map without warnings.
- Winlogbeat events keep `host.name` in `unmapped`, because Winlogbeat sets it to the computer of a forwarded event. The logger device is the computer of the event only when the agent name matches it, and forwarded events have no logger device. WEC bookmark events (EventForwarder 111) map without warnings and without the rendering error that Winlogbeat reports as their message.
- PowerShell 7 (PowerShellCore) events 4100 to 4106 map like those of Windows PowerShell instead of to Base Events.
- Service Control Manager state changes 7036, terminations 7031 and 7034, and failures 7000 and 7023 map to Windows Service Activity instead of Application Lifecycle. `win_service.name` holds the service key name from the binary data, such as `Spooler`, and `win_service.labels` the display name. The state code of 7036 decides the activity: Start, Stop, or Pause, and Other with the state text for pending states.
- Service start type changes 7040 keep an unknown start type as Windows writes it in the Other caption, instead of in lowercase.
- Windows Filtering Platform events keep the source and destination that Windows names: the remote initiator of an inbound connection is the source, and the interface belongs to the local endpoint. Dropped packets 5152 map to Network Activity Traffic with action Denied and disposition Dropped, permitted listens 5154 to Listen with the listener as destination, and permitted binds 5158 to Other named by their layer, such as `Resource Assignment`. A filter ID of 0 names no firewall rule.
- Code Integrity policy activations 3099 map to Device Config State Change with activity Log, the policy in `policy`, and the status from `Status`. App Control decisions keep the policy ID in `unmapped`.
- AppLocker decisions report the policy decision as `action_id` and `disposition_id` instead of a fixed `status_detail`: allowed files are Allowed, blocked files Denied and Blocked, and files that audit mode would block Allowed and Detected.
- AppLocker decisions map by their rule collection: executables to Process Activity Launch, with the started process and its PID from `TargetProcessId` and the starting process as actor; DLLs to Module Activity Load; and scripts to Script Activity Execute, with the interpreter as actor. Windows Installer files stay Application Lifecycle. `FileHash` is an Authenticode hash and maps as an Other hash named `FileHash`, never as SHA-256.
