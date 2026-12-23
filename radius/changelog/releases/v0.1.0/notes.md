The new FreeRADIUS package maps the authentication results of radiusd to OCSF Authentication events.

## 🚀 Features

### FreeRADIUS package

The library now includes a `radius` package that maps the authentication results of FreeRADIUS to OCSF Authentication events. It reads the messages of `radiusd` from Syslog or from `radius.log`:

```tql
from_file "/var/log/freeradius/radius.log" {
  read_lines
}
radius::ocsf::normalize
```

The package maps `Login OK`, `Login incorrect`, `Invalid user`, `Rejected in post-auth`, and `Multiple logins` with the user and realm, the RADIUS client, the MAC or IP address of the calling station, and the reason for a rejection. Other messages become OCSF Base Events. Use `radius::parse` and `radius::ocsf::map` to inspect or enrich the parsed event before the mapping.

*By @tobim in #310.*
