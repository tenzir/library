---
title: UDM outcomes, context, and leftovers in OCSF and back
type: change
authors:
  - zedoraps
created: 2026-12-02T11:28:22.240838Z
---

The UDM mappings carry more of the record in both directions:

- UDM events keep their class when the method, message type, or command has no OCSF activity, with activity Other and the source value as `activity_name`; Other activities carry the UDM event type as `activity_name`.
- HTTP status is Success for response codes 100–399 and Failure for 400–599; DNS status is Success for `NOERROR` and Failure for other codes, and codes outside the OCSF enum are Other with the code in `rcode`.
- `securityResult.action` sets the Security Control action and disposition outside findings and the status of `USER_LOGIN` and `USER_LOGOUT`; a challenged login has the status `CHALLENGE`.
- `securityResult.severity` sets `severity_id` for every class and is Unknown otherwise; UDM entities have an Unknown severity.
- `network.direction` sets `connection_info.direction_id`, a logon type in `extensions.auth.mechanism` sets `logon_type_id`, and DNS record type numbers become mnemonics such as `A`.
- UDM fields without an OCSF attribute stay in `unmapped` for every class, including severities outside the OCSF scale and target users, groups, or files of classes without them.
- OCSF events mapped to UDM write `securityResult.action` from the action and disposition, or from the status of an authentication, and DNS record types as numbers.
