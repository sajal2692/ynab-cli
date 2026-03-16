from __future__ import annotations

import click

from ynab_cli import api, config
from ynab_cli.output import output

PLAN_COLS = [
    ("id", "ID"),
    ("name", "Name"),
    ("last_modified_on", "Last Modified"),
]


@click.group()
def plans():
    """Manage plans (budgets)."""


@plans.command("list")
@click.option("--include-accounts", is_flag=True, help="Include account info.")
@click.option("--table", "use_table", is_flag=True, hidden=True)
@click.pass_context
def list_plans(ctx, include_accounts, use_table):
    """List all plans."""
    params = {}
    if include_accounts:
        params["include_accounts"] = "true"
    data = api.get("/plans", params=params)
    output(data["data"]["plans"], table_columns=PLAN_COLS)


@plans.command()
@click.argument("plan_id", default="last-used")
@click.pass_context
def view(ctx, plan_id):
    """View a single plan (full export)."""
    data = api.get(f"/plans/{plan_id}")
    output(data["data"]["plan"])


@plans.command()
@click.argument("plan_id", default="last-used")
@click.pass_context
def settings(ctx, plan_id):
    """View plan settings."""
    data = api.get(f"/plans/{plan_id}/settings")
    output(data["data"]["settings"])


@plans.command("set-default")
@click.argument("plan_id")
def set_default(plan_id):
    """Set the default plan ID for CLI commands."""
    config.set_default_plan_id(plan_id)
    click.echo(f"Default plan set to {plan_id}")
