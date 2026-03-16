from __future__ import annotations

import click

from ynab_cli import api
from ynab_cli.output import output

MONTH_COLS = [
    ("month", "Month"),
    ("income", "Income"),
    ("budgeted", "Budgeted"),
    ("activity", "Activity"),
    ("to_be_budgeted", "To Be Budgeted"),
    ("age_of_money", "Age of Money"),
]


@click.group()
def months():
    """View plan months."""


@months.command("list")
@click.pass_context
def list_months(ctx):
    """List all plan months."""
    data = api.get("/plans/{plan_id}/months", ctx=ctx)
    output(data["data"]["months"], table_columns=MONTH_COLS)


@months.command()
@click.argument("month")
@click.pass_context
def view(ctx, month):
    """View a single plan month (use ISO date like 2026-03-01 or 'current')."""
    data = api.get(f"/plans/{{plan_id}}/months/{month}", ctx=ctx)
    output(data["data"]["month"])
