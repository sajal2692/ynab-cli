from __future__ import annotations

import click

from ynab_cli import api
from ynab_cli.output import output

TXN_COLS = [
    ("id", "ID"),
    ("date", "Date"),
    ("amount", "Amount"),
    ("payee_name", "Payee"),
    ("category_name", "Category"),
    ("account_name", "Account"),
    ("memo", "Memo"),
    ("cleared", "Cleared"),
    ("approved", "Approved"),
]


@click.group()
def transactions():
    """Manage transactions."""


@transactions.command("list")
@click.option("--since", "since_date", default=None, help="Only transactions on or after this date (YYYY-MM-DD).")
@click.option("--type", "txn_type", type=click.Choice(["uncategorized", "unapproved"]), default=None)
@click.option("--account", "account_id", default=None, help="Filter by account ID.")
@click.option("--category", "category_id", default=None, help="Filter by category ID.")
@click.option("--payee", "payee_id", default=None, help="Filter by payee ID.")
@click.option("--month", default=None, help="Filter by month (YYYY-MM-DD or 'current').")
@click.pass_context
def list_transactions(ctx, since_date, txn_type, account_id, category_id, payee_id, month):
    """List transactions."""
    params = {}
    if since_date:
        params["since_date"] = since_date
    if txn_type:
        params["type"] = txn_type

    if account_id:
        path = f"/plans/{{plan_id}}/accounts/{account_id}/transactions"
    elif category_id:
        path = f"/plans/{{plan_id}}/categories/{category_id}/transactions"
    elif payee_id:
        path = f"/plans/{{plan_id}}/payees/{payee_id}/transactions"
    elif month:
        path = f"/plans/{{plan_id}}/months/{month}/transactions"
    else:
        path = "/plans/{plan_id}/transactions"

    data = api.get(path, ctx=ctx, params=params)
    output(data["data"]["transactions"], table_columns=TXN_COLS)


@transactions.command()
@click.argument("transaction_id")
@click.pass_context
def view(ctx, transaction_id):
    """View a single transaction."""
    data = api.get(f"/plans/{{plan_id}}/transactions/{transaction_id}", ctx=ctx)
    output(data["data"]["transaction"], table_columns=TXN_COLS)


@transactions.command()
@click.option("--account", "account_id", required=True, help="Account ID.")
@click.option("--date", required=True, help="Transaction date (YYYY-MM-DD).")
@click.option("--amount", required=True, type=float, help="Amount in dollars (negative for outflow).")
@click.option("--payee-name", default=None, help="Payee name.")
@click.option("--payee-id", default=None, help="Payee ID.")
@click.option("--category-id", default=None, help="Category ID.")
@click.option("--memo", default=None, help="Memo.")
@click.option("--cleared", type=click.Choice(["cleared", "uncleared", "reconciled"]), default=None)
@click.option("--approved/--no-approved", default=None)
@click.option("--flag", "flag_color", type=click.Choice(["red", "orange", "yellow", "green", "blue", "purple"]),
              default=None)
@click.pass_context
def create(ctx, account_id, date, amount, payee_name, payee_id, category_id, memo, cleared, approved, flag_color):
    """Create a transaction."""
    txn = {
        "account_id": account_id,
        "date": date,
        "amount": int(amount * 1000),
    }
    if payee_name is not None:
        txn["payee_name"] = payee_name
    if payee_id is not None:
        txn["payee_id"] = payee_id
    if category_id is not None:
        txn["category_id"] = category_id
    if memo is not None:
        txn["memo"] = memo
    if cleared is not None:
        txn["cleared"] = cleared
    if approved is not None:
        txn["approved"] = approved
    if flag_color is not None:
        txn["flag_color"] = flag_color

    data = api.post("/plans/{plan_id}/transactions", ctx=ctx, json={"transaction": txn})
    output(data["data"]["transaction"], table_columns=TXN_COLS)


@transactions.command()
@click.argument("transaction_id")
@click.option("--account", "account_id", default=None, help="Account ID.")
@click.option("--date", default=None, help="Transaction date (YYYY-MM-DD).")
@click.option("--amount", type=float, default=None, help="Amount in dollars.")
@click.option("--payee-name", default=None)
@click.option("--payee-id", default=None)
@click.option("--category-id", default=None)
@click.option("--memo", default=None)
@click.option("--cleared", type=click.Choice(["cleared", "uncleared", "reconciled"]), default=None)
@click.option("--approved/--no-approved", default=None)
@click.option("--flag", "flag_color", type=click.Choice(["red", "orange", "yellow", "green", "blue", "purple"]),
              default=None)
@click.pass_context
def update(ctx, transaction_id, account_id, date, amount, payee_name, payee_id, category_id, memo, cleared, approved,
           flag_color):
    """Update a transaction."""
    txn = {}
    if account_id is not None:
        txn["account_id"] = account_id
    if date is not None:
        txn["date"] = date
    if amount is not None:
        txn["amount"] = int(amount * 1000)
    if payee_name is not None:
        txn["payee_name"] = payee_name
    if payee_id is not None:
        txn["payee_id"] = payee_id
    if category_id is not None:
        txn["category_id"] = category_id
    if memo is not None:
        txn["memo"] = memo
    if cleared is not None:
        txn["cleared"] = cleared
    if approved is not None:
        txn["approved"] = approved
    if flag_color is not None:
        txn["flag_color"] = flag_color
    if not txn:
        click.echo("No updates specified.", err=True)
        return

    data = api.put(f"/plans/{{plan_id}}/transactions/{transaction_id}", ctx=ctx, json={"transaction": txn})
    output(data["data"]["transaction"], table_columns=TXN_COLS)


@transactions.command()
@click.argument("transaction_id")
@click.pass_context
def delete(ctx, transaction_id):
    """Delete a transaction."""
    data = api.delete(f"/plans/{{plan_id}}/transactions/{transaction_id}", ctx=ctx)
    output(data["data"]["transaction"], table_columns=TXN_COLS)


@transactions.command("import")
@click.pass_context
def import_transactions(ctx):
    """Import transactions from linked accounts."""
    data = api.post("/plans/{plan_id}/transactions/import", ctx=ctx)
    ids = data["data"].get("transaction_ids", [])
    click.echo(f"Imported {len(ids)} transaction(s).")
    if ids:
        output(ids)
