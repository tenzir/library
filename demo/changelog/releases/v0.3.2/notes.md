This release simplifies the `demo::openssh` feed, which now parses replayed records in place. The events stay the same.

## 🔧 Changes

### OpenSSH replay without a print-and-parse step

The `demo::openssh` feed now parses each replayed record with `parse_syslog` instead of printing it as a line and reading it back with `read_syslog`. The events stay the same.

*By @zedoraps in #285.*
