from __future__ import annotations

import json

import click
from rich.console import Console
from rich.table import Table

MILLIUNIT_FIELDS = {
    "amount", "balance", "cleared_balance", "uncleared_balance",
    "budgeted", "activity", "income", "to_be_budgeted",
    "goal_target", "goal_under_funded", "goal_overall_funded",
    "goal_overall_left", "debt_original_balance",
}


def _convert_milliunits(data):
    if isinstance(data, dict):
        return {
            k: round(v / 1000, 2) if k in MILLIUNIT_FIELDS and isinstance(v, (int, float)) else _convert_milliunits(v)
            for k, v in data.items()
        }
    if isinstance(data, list):
        return [_convert_milliunits(item) for item in data]
    return data


def output(data, *, table_columns: list[tuple[str, str]] | None = None) -> None:
    ctx = click.get_current_context()
    use_table = ctx.obj.get("table", False)
    compact = ctx.obj.get("compact", False)
    data = _convert_milliunits(data)

    if use_table and table_columns:
        _print_table(data, table_columns)
    else:
        indent = None if compact else 2
        click.echo(json.dumps(data, indent=indent, default=str))


def _print_table(data, columns: list[tuple[str, str]]) -> None:
    console = Console()
    table = Table(show_header=True, header_style="bold")
    for _, header in columns:
        table.add_column(header)

    rows = data if isinstance(data, list) else [data]
    for row in rows:
        values = []
        for key, _ in columns:
            val = row.get(key, "")
            values.append(str(val) if val is not None else "")
        table.add_row(*values)

    console.print(table)
