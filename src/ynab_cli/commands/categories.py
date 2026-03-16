from __future__ import annotations

import click

from ynab_cli import api
from ynab_cli.output import output

CATEGORY_COLS = [
    ("id", "ID"),
    ("name", "Name"),
    ("category_group_name", "Group"),
    ("budgeted", "Budgeted"),
    ("activity", "Activity"),
    ("balance", "Balance"),
]

GROUP_COLS = [
    ("id", "ID"),
    ("name", "Name"),
    ("hidden", "Hidden"),
]


@click.group()
def categories():
    """Manage categories."""


@categories.command("list")
@click.pass_context
def list_categories(ctx):
    """List all categories grouped by category group."""
    data = api.get("/plans/{plan_id}/categories", ctx=ctx)
    output(data["data"]["category_groups"])


@categories.command()
@click.argument("category_id")
@click.pass_context
def view(ctx, category_id):
    """View a single category."""
    data = api.get(f"/plans/{{plan_id}}/categories/{category_id}", ctx=ctx)
    output(data["data"]["category"], table_columns=CATEGORY_COLS)


@categories.command()
@click.option("--group-id", required=True, help="Category group ID.")
@click.option("--name", required=True, help="Category name.")
@click.option("--note", default=None, help="Category note.")
@click.option("--goal-target", type=float, default=None, help="Goal target amount in dollars.")
@click.option("--goal-target-date", default=None, help="Goal target date (YYYY-MM-DD).")
@click.pass_context
def create(ctx, group_id, name, note, goal_target, goal_target_date):
    """Create a new category."""
    body = {"category_group_id": group_id, "name": name}
    if note is not None:
        body["note"] = note
    if goal_target is not None:
        body["goal_target"] = int(goal_target * 1000)
    if goal_target_date is not None:
        body["goal_target_date"] = goal_target_date
    data = api.post("/plans/{plan_id}/categories", ctx=ctx, json={"category": body})
    output(data["data"]["category"], table_columns=CATEGORY_COLS)


@categories.command()
@click.argument("category_id")
@click.option("--name", default=None, help="New name.")
@click.option("--note", default=None, help="New note.")
@click.option("--group-id", default=None, help="Move to category group.")
@click.option("--goal-target", type=float, default=None, help="Goal target in dollars.")
@click.option("--goal-target-date", default=None, help="Goal target date (YYYY-MM-DD).")
@click.pass_context
def update(ctx, category_id, name, note, group_id, goal_target, goal_target_date):
    """Update a category."""
    body = {}
    if name is not None:
        body["name"] = name
    if note is not None:
        body["note"] = note
    if group_id is not None:
        body["category_group_id"] = group_id
    if goal_target is not None:
        body["goal_target"] = int(goal_target * 1000)
    if goal_target_date is not None:
        body["goal_target_date"] = goal_target_date
    if not body:
        click.echo("No updates specified.", err=True)
        return
    data = api.patch(f"/plans/{{plan_id}}/categories/{category_id}", ctx=ctx, json={"category": body})
    output(data["data"]["category"], table_columns=CATEGORY_COLS)


@categories.command("view-month")
@click.argument("category_id")
@click.option("--month", required=True, help="Month in ISO format (e.g. 2026-03-01) or 'current'.")
@click.pass_context
def view_month(ctx, category_id, month):
    """View a category for a specific month."""
    data = api.get(f"/plans/{{plan_id}}/months/{month}/categories/{category_id}", ctx=ctx)
    output(data["data"]["category"], table_columns=CATEGORY_COLS)


@categories.command("update-month")
@click.argument("category_id")
@click.option("--month", required=True, help="Month in ISO format (e.g. 2026-03-01) or 'current'.")
@click.option("--budgeted", required=True, type=float, help="Assigned amount in dollars.")
@click.pass_context
def update_month(ctx, category_id, month, budgeted):
    """Update assigned amount for a category in a specific month."""
    data = api.patch(
        f"/plans/{{plan_id}}/months/{month}/categories/{category_id}",
        ctx=ctx,
        json={"category": {"budgeted": int(budgeted * 1000)}},
    )
    output(data["data"]["category"], table_columns=CATEGORY_COLS)


@categories.command("create-group")
@click.option("--name", required=True, help="Category group name.")
@click.pass_context
def create_group(ctx, name):
    """Create a new category group."""
    data = api.post("/plans/{plan_id}/category_groups", ctx=ctx, json={"category_group": {"name": name}})
    output(data["data"]["category_group"], table_columns=GROUP_COLS)


@categories.command("update-group")
@click.argument("group_id")
@click.option("--name", required=True, help="New group name.")
@click.pass_context
def update_group(ctx, group_id, name):
    """Update a category group."""
    data = api.patch(
        f"/plans/{{plan_id}}/category_groups/{group_id}",
        ctx=ctx,
        json={"category_group": {"name": name}},
    )
    output(data["data"]["category_group"], table_columns=GROUP_COLS)
