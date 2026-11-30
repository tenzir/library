The abuse.ch package collects Feodo Tracker, MalwareBazaar, SSLBL, ThreatFox, and URLhaus feeds as one package and normalizes their indicators to OCSF 1.9 OSINT Inventory Info events.

## 💥 Breaking changes

### Consolidated abuse.ch feeds

The abuse.ch feeds now install as one `abusech` package instead of separate feed-specific packages.

Use the namespaced feed operators to fetch and map threat intelligence from Feodo Tracker, MalwareBazaar, SSLBL, ThreatFox, and URLhaus:

```tql
abusech::threatfox::fetch
abusech::threatfox::ocsf::normalize
```

Installations that previously used the standalone abuse.ch feed packages must switch to the corresponding `abusech::*` operators.

*By @mavam and @codex in #147.*

### OCSF 1.9 normalization contracts

Use the feed-specific `normalize` operators to turn structured abuse.ch rows into OCSF 1.9 events:

```tql
abusech::threatfox::ocsf::normalize
```

*By @mavam and @codex.*

## 🔧 Changes

### Expanded OCSF 1.9 field coverage

The OCSF mappings now expose ThreatFox indicator IDs, reporters, and Malpedia references as OSINT metadata. MalwareBazaar telfhash and gimphash fingerprints move into file hashes with their algorithm names. Other feed-specific fields remain in `unmapped`.

*By @mavam in #191.*

### Unwrapping without an NDJSON round trip

The `abusech::malwarebazaar::unwrap` and `abusech::threatfox::unwrap` operators no longer print each row as NDJSON and parse it back. Each row still keeps only the fields of its own element, and the events stay the same.

*By @zedoraps in #285.*
