The OCSF quality example streams the Okta System Log with okta::fetch alone, without every.

## 🐞 Bug fixes

### Continuous Okta ingestion in the OCSF quality example

The example that quarantines OCSF events with quality problems now streams the Okta System Log with `okta::fetch` alone instead of inside `every 30s`. The operator polls continuously and never finishes, so `every` never started a second iteration.

*By @mavam in #287.*
