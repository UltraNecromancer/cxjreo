# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Command-line interface for ForecastForge.

Exports :func:`main`, the console-script entry point declared in
``pyproject.toml`` as ``forecastforge``, and :func:`build_parser` for
introspection and tests.
"""

from __future__ import annotations

from forecastforge.cli.main import build_parser, main

__all__ = ["build_parser", "main"]
