The Microsoft package runs on Tenzir 7, which keeps parsed values as strings by default and rejects `move` in conditional branches.

## 🐞 Bug fixes

### Operators compile on Tenzir 7

Tenzir 7 rejects `move` in a conditional branch that may be skipped. The operators now read such fields without `move` and drop them afterwards, so their output stays the same.

*By @zedoraps in #288.*

### Operators keep their types on Tenzir 7

Tenzir 7 parsers keep values as strings by default and no longer accept `raw=true`. The operators now pass `infer_types=true` where they relied on inferred types, and drop `raw=true` where they kept strings, so their output stays the same.

*By @zedoraps in #288.*

### Windows normalizer starts when optional arguments lose their defaults

The Windows normalizer now passes its optional event arguments explicitly. Before, an install that dropped `default: null` failed at startup with "required argument `activity_name` was not provided" and stopped the whole pipeline. The mapping output is unchanged.

*By @zedoraps in #286.*
