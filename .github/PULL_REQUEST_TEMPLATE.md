## Summary

Describe the change, why it is needed, and any relevant BCP 47, CLDR, or MF2 specification details.

## Checklist

- [ ] Followed the Live-Blood Ground-Truth Protocol (`blood --version`, `blood guide`, `blood map --sig`, `blood show`)
- [ ] Preserved `caps: []`, zero FFI, and zero `std.Unsafe` in `pkg/i18n/package.blood` and all library modules
- [ ] Kept `.blood`, `.py`, and `.sh` files `<= 500` lines soft (`<= 650` hard) with zero em dashes (`U+2014`) and zero local home paths
- [ ] Added or updated unit, property, or fuzz tests for changed behavior
- [ ] Updated `README.md` and all 14 `docs/i18n/README.*.md` files if public APIs or examples changed
- [ ] Ran `./scripts/gate.sh` locally and confirmed all gates pass
