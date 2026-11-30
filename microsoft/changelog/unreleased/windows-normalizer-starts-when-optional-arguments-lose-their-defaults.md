---
title: Windows normalizer starts when optional arguments lose their defaults
type: bugfix
authors:
  - zedoraps
prs:
  - 286
created: 2026-11-30T12:25:19.292444Z
---

The Windows normalizer now passes its optional event arguments explicitly. Before, an install that dropped `default: null` failed at startup with "required argument `activity_name` was not provided" and stopped the whole pipeline. The mapping output is unchanged.
