# `pkg/i18n_time` Agent Map

Companion package `i18n.time` (`namespace i18n.time`, `caps: [.Fs]`) bridging `i18n` with `pkg/time` (TZif zones) and `std.time`.

## Non-Discoverable Invariants

1. **Capability Isolation (`caps: [.Fs]`):**
   - `needs { std.sys.Fs }` is strictly confined to `load_zone` and `load_zone_from_dir` (`time.blood`).
   - All `ZonedDateTime` resolution (`from_timestamp`, `utc`, `fixed`, `from_civil`), GMT offset formatting, timezone display names, and MF2 `:time:zoned` formatting are pure (`needs {}`).
2. **Safety & Overflow Guards:**
   - Default `@overflow(trap)` traps on signed multiplication overflow: always validate timestamps against `[MIN_TIMESTAMP_SECS, MAX_TIMESTAMP_SECS]` via `unix_secs_to_timestamp` and use `std.i64.unsigned_abs` before formatting signed offsets.
   - `from_civil` `.Gap` `.Earlier` resolves `(local_secs - gap_secs) - before.offset_secs` and re-queries `tz.date_time_at(ts)` and `tz.offset_at_timestamp(ts)` for consistent `ZonedDateTime` fields.
   - Preserve existing `-u-` extensions in `:time:zoned` via `locale.with_hour_cycle(hc)`.
3. **Lexicon, Hygiene & Verification:**
   - `blood-lint.json` (`{"lexicon": true}`) must report `0` findings (`count == 0`); error and style enums are named `i18n.time.Error` and `i18n.time.ZoneNameStyle` to avoid namespace stutter.
   - Maintain `100%` `///` doc comments on `pub` items, `<= 500` lines soft per `.blood` file, zero `U+2014` em dashes, and zero `std.Unsafe`/`ffi:`.
   - Verify: `blood check`, `blood lint --json`, `blood test i18n.time`, `blood test i18n.time --fuzz 10s --tag fuzz`, `blood map --docs 'i18n.time.*'`.
