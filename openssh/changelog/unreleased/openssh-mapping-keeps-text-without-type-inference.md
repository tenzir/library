---
title: OpenSSH mapping keeps text without type inference
type: bugfix
authors:
  - zedoraps
created: 2026-12-06T10:34:59Z
---

The OpenSSH operators no longer infer types, so user names such as `007` keep their text. `openssh::ocsf::map` converts times, addresses, and numbers itself and keeps malformed values in `unmapped`.
