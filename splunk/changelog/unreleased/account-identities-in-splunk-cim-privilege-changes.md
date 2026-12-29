---
title: Account identities in Splunk CIM privilege changes
type: bugfix
authors:
  - zedoraps
prs:
  - 306
created: 2026-12-23T09:52:59.340436Z
---

CIM conversions keep a user grant on a group distinct from a grant to that group. User IDs survive the round trip, and local rights no longer create a resource from the account. When a group lists members with missing names or IDs, the first account keeps only its own attributes.
