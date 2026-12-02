---
title: Windows authentication and access details
type: change
authors:
  - zedoraps
created: 2026-12-02T09:00:00.000000Z
---

Some Windows events report their activity and outcome more precisely:

- Object access 4663 on a file or registry key takes its activity from a single access right, such as Delete for `DELETE`. Other combinations stay Other, named by their access rights, which move to `unmapped.access_list`.
- Defender 1117 maps the action it took to `action_id`, and detections 1116 are Observed and Detected.
- NTLM 4776 and Kerberos 4768, 4769, and 4771 failures name the reason for their error code in `status_detail`.
- Kerberos pre-authentication failures 4771 have activity Preauth, and share access 5140 is named `Tree Connect`.
- DNS-Client and Sysmon queries without records of the queried type (9501) are NoError and Success.
- BITS URLs mask a password as `****`, also in `raw_data`, and a started transfer 59 has status Unknown.
