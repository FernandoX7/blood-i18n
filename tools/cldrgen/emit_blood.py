"""Facade emitting all 8 deduplicated Blood data modules for `--profile core`."""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

from emit_blood_core import (
    render_cldr_currencies_blood,
    render_cldr_locale_blood,
)
from emit_blood_numbers import render_cldr_numbers_blood
from emit_blood_text import render_cldr_dates_blood, render_cldr_display_blood
from emit_blood_units import render_cldr_ranges_skeletons_blood, render_cldr_units_blood
from plurals_compile import compile_plural_tables, render_cldr_plurals_blood


def generate_all_blood_files(ir: dict) -> dict[str, str]:
    """Generates all 8 deduplicated Blood data modules for `--profile core`."""
    compiled_plurals = compile_plural_tables(
        ir["plurals_cardinal"], ir["plurals_ordinal"], ir["plural_ranges"]
    )
    return {
        "data/cldr_plurals.blood": render_cldr_plurals_blood(compiled_plurals),
        "data/cldr_locale.blood": render_cldr_locale_blood(ir),
        "data/cldr_currencies.blood": render_cldr_currencies_blood(ir),
        "data/cldr_numbers.blood": render_cldr_numbers_blood(ir),
        "data/cldr_dates.blood": render_cldr_dates_blood(ir),
        "data/cldr_display.blood": render_cldr_display_blood(ir),
        "data/cldr_units.blood": render_cldr_units_blood(ir),
        "data/cldr_ranges_skeletons.blood": render_cldr_ranges_skeletons_blood(ir),
    }
