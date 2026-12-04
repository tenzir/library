---
title: CIM fallback fields stay in unmapped
type: change
authors:
  - zedoraps
created: 2026-12-04T19:13:02.131451Z
---

When a CIM event has both a preferred field and its fallback, the OCSF mapping now keeps the unused fallback in `unmapped` instead of dropping it:

- `user` next to `user_name`, `src_user` next to `src_user_name`, `user_role` next to `user_type`
- `object` and `object_category` in Account Change
- `app` next to `authentication_service`, `signature_id` next to `id`
- `vendor_product` next to `product`, `result` next to `reason`, `src_nt_host` and `dest_nt_host` next to the DNS names
