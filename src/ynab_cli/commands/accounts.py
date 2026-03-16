from __future__ import annotations

import click

from ynab_cli import api
from ynab_cli.output import output

ACCOUNT_COLS = [
    ("id", "ID"),
    ("name", "Name"),
    ("type", "Type"),
    ("balance", "Balance"),
    ("on_budget", "On Budget"),
    ("closed", "Closed"),
]


@click.group()
def accounts():
    """Manage accounts."""


@accounts.command("list")
@click.pass_context
def list_accounts(ctx):
    """List all accounts."""
    data = api.get("/plans/{plan_id}/accounts", ctx=ctx)
    output(data["data"]["accounts"], table_columns=ACCOUNT_COLS)


@accounts.command()
@click.argument("account_id")
@click.pass_context
def view(ctx, account_id):
    """View a single account."""
    data = api.get(f"/plans/{{plan_id}}/accounts/{account_id}", ctx=ctx)
    output(data["data"]["account"], table_columns=ACCOUNT_COLS)


@accounts.command()
@click.option("--name", required=True, help="Account name.")
@click.option("--type", "account_type", required=True,
              type=click.Choice(["checking", "savings", "cash", "creditCard", "lineOfCredit",
                                 "otherAsset", "otherLiability", "mortgage", "autoLoan",
                                 "studentLoan", "personalLoan", "medicalDebt", "otherDebt"]),
              help="Account type.")
@click.option("--balance", required=True, type=float, help="Starting balance in dollars.")
@click.pass_context
def create(ctx, name, account_type, balance):
    """Create a new account."""
    data = api.post(
        "/plans/{plan_id}/accounts",
        ctx=ctx,
        json={"account": {"name": name, "type": account_type, "balance": int(balance * 1000)}},
    )
    output(data["data"]["account"], table_columns=ACCOUNT_COLS)
