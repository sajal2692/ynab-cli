from __future__ import annotations

import click

from ynab_cli import api
from ynab_cli.output import output

SCHEDULED_COLS = [
    ("id", "ID"),
    ("date_next", "Next Date"),
    ("frequency", "Frequency"),
    ("amount", "Amount"),
    ("payee_name", "Payee"),
    ("category_name", "Category"),
    ("account_name", "Account"),
    ("memo", "Memo"),
]

FREQUENCIES = [
    "never", "daily", "weekly", "everyOtherWeek", "twiceAMonth",
    "every4Weeks", "monthly", "everyOtherMonth", "every3Months",
    "every4Months", "twiceAYear", "yearly", "everyOtherYear",
]


@click.group()
def scheduled():
    """Manage scheduled transactions."""


@scheduled.command("list")
@click.pass_context
def list_scheduled(ctx):
    """List all scheduled transactions."""
    data = api.get("/plans/{plan_id}/scheduled_transactions", ctx=ctx)
    output(data["data"]["scheduled_transactions"], table_columns=SCHEDULED_COLS)


@scheduled.command()
@click.argument("scheduled_transaction_id")
@click.pass_context
def view(ctx, scheduled_transaction_id):
    """View a scheduled transaction."""
    data = api.get(f"/plans/{{plan_id}}/scheduled_transactions/{scheduled_transaction_id}", ctx=ctx)
    output(data["data"]["scheduled_transaction"], table_columns=SCHEDULED_COLS)


@scheduled.command()
@click.option("--account", "account_id", required=True, help="Account ID.")
@click.option("--date", required=True, help="Date (YYYY-MM-DD).")
@click.option("--amount", required=True, type=float, help="Amount in dollars (negative for outflow).")
@click.option("--frequency", required=True, type=click.Choice(FREQUENCIES), help="Recurrence frequency.")
@click.option("--payee-name", default=None)
@click.option("--payee-id", default=None)
@click.option("--category-id", default=None)
@click.option("--memo", default=None)
@click.option("--flag", "flag_color", type=click.Choice(["red", "orange", "yellow", "green", "blue", "purple"]),
              default=None)
@click.pass_context
def create(ctx, account_id, date, amount, frequency, payee_name, payee_id, category_id, memo, flag_color):
    """Create a scheduled transaction."""
    txn = {
        "account_id": account_id,
        "date": date,
        "amount": int(amount * 1000),
        "frequency": frequency,
    }
    if payee_name is not None:
        txn["payee_name"] = payee_name
    if payee_id is not None:
        txn["payee_id"] = payee_id
    if category_id is not None:
        txn["category_id"] = category_id
    if memo is not None:
        txn["memo"] = memo
    if flag_color is not None:
        txn["flag_color"] = flag_color

    data = api.post("/plans/{plan_id}/scheduled_transactions", ctx=ctx, json={"scheduled_transaction": txn})
    output(data["data"]["scheduled_transaction"], table_columns=SCHEDULED_COLS)


@scheduled.command()
@click.argument("scheduled_transaction_id")
@click.option("--account", "account_id", default=None)
@click.option("--date", default=None)
@click.option("--amount", type=float, default=None)
@click.option("--frequency", type=click.Choice(FREQUENCIES), default=None)
@click.option("--payee-name", default=None)
@click.option("--payee-id", default=None)
@click.option("--category-id", default=None)
@click.option("--memo", default=None)
@click.option("--flag", "flag_color", type=click.Choice(["red", "orange", "yellow", "green", "blue", "purple"]),
              default=None)
@click.pass_context
def update(ctx, scheduled_transaction_id, account_id, date, amount, frequency, payee_name, payee_id, category_id,
           memo, flag_color):
    """Update a scheduled transaction."""
    txn = {}
    if account_id is not None:
        txn["account_id"] = account_id
    if date is not None:
        txn["date"] = date
    if amount is not None:
        txn["amount"] = int(amount * 1000)
    if frequency is not None:
        txn["frequency"] = frequency
    if payee_name is not None:
        txn["payee_name"] = payee_name
    if payee_id is not None:
        txn["payee_id"] = payee_id
    if category_id is not None:
        txn["category_id"] = category_id
    if memo is not None:
        txn["memo"] = memo
    if flag_color is not None:
        txn["flag_color"] = flag_color
    if not txn:
        click.echo("No updates specified.", err=True)
        return

    data = api.put(
        f"/plans/{{plan_id}}/scheduled_transactions/{scheduled_transaction_id}",
        ctx=ctx,
        json={"scheduled_transaction": txn},
    )
    output(data["data"]["scheduled_transaction"], table_columns=SCHEDULED_COLS)


@scheduled.command()
@click.argument("scheduled_transaction_id")
@click.pass_context
def delete(ctx, scheduled_transaction_id):
    """Delete a scheduled transaction."""
    data = api.delete(f"/plans/{{plan_id}}/scheduled_transactions/{scheduled_transaction_id}", ctx=ctx)
    output(data["data"]["scheduled_transaction"], table_columns=SCHEDULED_COLS)
