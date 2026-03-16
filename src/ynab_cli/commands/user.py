from __future__ import annotations

import click

from ynab_cli import api
from ynab_cli.output import output


@click.group()
def user():
    """User information."""


@user.command("info")
@click.pass_context
def info(ctx):
    """Show authenticated user info."""
    data = api.get("/user")
    output(data["data"]["user"])
