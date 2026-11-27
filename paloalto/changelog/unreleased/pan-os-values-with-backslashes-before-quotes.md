---
title: Backslashes in PAN-OS values
type: bugfix
authors:
  - zedoraps
created: 2026-11-27T16:58:58.802006Z
---

Backslashes in PAN-OS values stay as PAN-OS writes them. Before, the parser read them as escape characters:

- A user such as `example\tom` or `example\nadia` contained a tab or a line break instead of `\t` or `\n`, so the user's domain and name weren't split.
- A backslash before a quote, such as in a user agent with `\"` or in application characteristics that PAN-OS encloses in `\"`, ended the column early and shifted all later columns of the record.
