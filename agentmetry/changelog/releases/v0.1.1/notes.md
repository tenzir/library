The Agentmetry package runs on Tenzir 7, which rejects `move` in conditional branches.

## 🐞 Bug fixes

### Exact Agentmetry timestamps

Timestamps are rounded to the microseconds that Agentmetry writes, so `2026-11-02T18:13:18.328751` no longer becomes `2026-11-02T18:13:18.328750999` on some Tenzir versions.

*By @zedoraps.*

### Operators compile on Tenzir 7

Tenzir 7 rejects `move` in a conditional branch that may be skipped. The operators now read such fields without `move` and drop them afterwards, so their output stays the same.

*By @zedoraps in #288.*
