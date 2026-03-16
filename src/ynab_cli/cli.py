from __future__ import annotations

import click

from ynab_cli.commands import accounts, auth, categories, months, payees, plans, scheduled, transactions, user


@click.group()
@click.option("--plan", "plan_id", default=None, help="Plan ID (overrides default).")
@click.option("--table", is_flag=True, help="Output as a rich table.")
@click.option("--compact", is_flag=True, help="Compact JSON output (no indentation).")
@click.pass_context
def cli(ctx, plan_id, table, compact):
    """YNAB CLI - interact with your YNAB budget from the command line."""
    ctx.ensure_object(dict)
    ctx.obj["plan_id"] = plan_id
    ctx.obj["table"] = table
    ctx.obj["compact"] = compact


cli.add_command(auth.auth)
cli.add_command(plans.plans)
cli.add_command(accounts.accounts)
cli.add_command(categories.categories)
cli.add_command(transactions.transactions)
cli.add_command(scheduled.scheduled)
cli.add_command(payees.payees)
cli.add_command(months.months)
cli.add_command(user.user)
