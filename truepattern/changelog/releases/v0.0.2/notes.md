The TruePattern package runs on Tenzir 7, which keeps parsed values as strings by default.

## 🐞 Bug fixes

### Operators keep their types on Tenzir 7

Tenzir 7 parsers keep values as strings by default and no longer accept `raw=true`. The operators now pass `infer_types=true` where they relied on inferred types, and drop `raw=true` where they kept strings, so their output stays the same.

*By @zedoraps in #288.*
