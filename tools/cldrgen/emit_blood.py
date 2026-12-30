"""Facade emitting all 13 deduplicated Blood data modules for `--profile core`."""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

from emit_blood_core import render_cldr_locale_blood
from emit_blood_currencies import render_cldr_currencies_blood
from emit_blood_display import render_cldr_display_blood
from emit_blood_nfc import render_unicode_nfc_blood
from emit_blood_numbers import render_cldr_numbers_blood
from emit_blood_ranges import render_cldr_ranges_skeletons_blood
from emit_blood_text import render_cldr_dates_blood
from emit_blood_text_p7 import (
    render_cldr_collation_blood,
    render_cldr_collation_han_blood,
    render_unicode_break_blood,
    render_unicode_casing_blood,
)
from emit_blood_units import render_cldr_units_blood
from plurals_compile import compile_plural_tables
from plurals_emit import render_cldr_plurals_blood


def generate_all_blood_files(ir: dict, text_ir: dict | None = None) -> dict[str, str]:
    """Generates all deduplicated Blood data modules for `--profile core`."""
    compiled_plurals = compile_plural_tables(
        ir["plurals_cardinal"], ir["plurals_ordinal"], ir["plural_ranges"]
    )
    out = {
        "pkg/i18n/data/cldr_plurals.blood": render_cldr_plurals_blood(compiled_plurals),
        "pkg/i18n/data/cldr_locale.blood": render_cldr_locale_blood(ir),
        "pkg/i18n/data/cldr_currencies.blood": render_cldr_currencies_blood(ir),
        "pkg/i18n/data/cldr_numbers.blood": render_cldr_numbers_blood(ir),
        "pkg/i18n/data/cldr_dates.blood": render_cldr_dates_blood(ir),
        "pkg/i18n/data/cldr_display.blood": render_cldr_display_blood(ir),
        "pkg/i18n/data/cldr_units.blood": render_cldr_units_blood(ir),
        "pkg/i18n/data/cldr_ranges_skeletons.blood": render_cldr_ranges_skeletons_blood(ir),
    }
    if text_ir is not None:
        out["pkg/i18n/data/unicode_casing.blood"] = render_unicode_casing_blood(text_ir)
        out["pkg/i18n/data/unicode_nfc.blood"] = render_unicode_nfc_blood(text_ir)
        out["pkg/i18n/data/unicode_break.blood"] = render_unicode_break_blood(text_ir)
        out["pkg/i18n/data/cldr_collation.blood"] = render_cldr_collation_blood(text_ir)
        out["pkg/i18n/data/cldr_collation_han.blood"] = render_cldr_collation_han_blood(text_ir)
    return out
