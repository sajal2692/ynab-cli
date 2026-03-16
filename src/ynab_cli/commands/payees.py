from __future__ import annotations

import click

from ynab_cli import api
from ynab_cli.output import output

PAYEE_COLS = [
    ("id", "ID"),
    ("name", "Name"),
    ("transfer_account_id", "Transfer Account"),
]

LOCATION_COLS = [
    ("id", "ID"),
    ("payee_id", "Payee ID"),
    ("latitude", "Latitude"),
    ("longitude", "Longitude"),
]


@click.group()
def payees():
    """Manage payees."""


@payees.command("list")
@click.pass_context
def list_payees(ctx):
    """List all payees."""
    data = api.get("/plans/{plan_id}/payees", ctx=ctx)
    output(data["data"]["payees"], table_columns=PAYEE_COLS)


@payees.command()
@click.argument("payee_id")
@click.pass_context
def view(ctx, payee_id):
    """View a single payee."""
    data = api.get(f"/plans/{{plan_id}}/payees/{payee_id}", ctx=ctx)
    output(data["data"]["payee"], table_columns=PAYEE_COLS)


@payees.command()
@click.argument("payee_id")
@click.option("--name", required=True, help="New payee name.")
@click.pass_context
def update(ctx, payee_id, name):
    """Update a payee."""
    data = api.patch(
        f"/plans/{{plan_id}}/payees/{payee_id}",
        ctx=ctx,
        json={"payee": {"name": name}},
    )
    output(data["data"]["payee"], table_columns=PAYEE_COLS)


@payees.command("locations")
@click.option("--payee-id", default=None, help="Filter locations by payee ID.")
@click.pass_context
def list_locations(ctx, payee_id):
    """List payee locations."""
    if payee_id:
        data = api.get(f"/plans/{{plan_id}}/payees/{payee_id}/payee_locations", ctx=ctx)
    else:
        data = api.get("/plans/{plan_id}/payee_locations", ctx=ctx)
    output(data["data"]["payee_locations"], table_columns=LOCATION_COLS)


@payees.command("location")
@click.argument("location_id")
@click.pass_context
def view_location(ctx, location_id):
    """View a single payee location."""
    data = api.get(f"/plans/{{plan_id}}/payee_locations/{location_id}", ctx=ctx)
    output(data["data"]["payee_location"], table_columns=LOCATION_COLS)
