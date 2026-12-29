---
title: Journald input and more OpenSSH messages
type: feature
authors:
  - zedoraps
prs:
  - 289
created: 2026-12-05T12:24:30Z
---

`openssh::ocsf::normalize` covers more inputs and messages:

- Journald records as `journalctl -o json` exports them.
- Connections without a login become SSH Activity Open, and disconnects and transfer summaries become SSH Activity Close with the bytes sent and received.
- Session starts with a shell or terminal join the login and set `session.terminal`.
- Bad protocol identification, MaxStartups drops, and write failures become Network Activity.
- Older message forms and more PAM records parse instead of becoming Base Events.
