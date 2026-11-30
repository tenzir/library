Adds additive-only `sekoia::ioc::sync` to create and update indicators in verified Sekoia IOC Collections without issuing DELETE (revocation and pruning are planned for a future live-validated release).

## 🚀 Features

### Additive-only IOC Collection sync operator

The `sekoia` package now includes an additive-only `sekoia::ioc::sync` operator to push and update indicators in Sekoia IOC Collections:

- Resolves and verifies target collections by explicit `ioc-collection--<uuid>` ID or community-scoped exact unique name (`community_uuid`), requiring single JSON envelopes, valid distinct UUIDs, matching name/community on creation, and an empty initial inventory for newly created collections.
- Creates missing active indicators in batches of up to 100 (`POST`) and updates changed metadata (`PUT`) with retries disabled (`max_retry_count=0`), confirming every write 1-to-1 (full UUID, active boolean state, collection ref, validity, exact STIX property, managed metadata, global key-to-ID uniqueness) and never echoing remote error bodies.
- Never issues `DELETE`: revocation, expiry-driven retirement, and pruning are planned for a later version once validated against a live Sekoia tenant.

```tql
abusech::threatfox::fetch auth_key=secret("ABUSECH_AUTH_KEY"), days=1
where ioc_type == "domain"
sekoia::ioc::sync api_key=secret("SEKOIA_API_KEY"),
  collection="tenzir-threatfox-domains",
  community_uuid="00000000-0000-0000-0000-000000000001",
  type="domain",
  value=ioc,
  description=malware_printable?,
  dry_run=true
```

*By @mavam.*
