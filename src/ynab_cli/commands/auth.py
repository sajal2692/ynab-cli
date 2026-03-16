from __future__ import annotations

import click
import keyring

from ynab_cli.api import KEYRING_SERVICE, KEYRING_USERNAME


@click.group()
def auth():
    """Manage API authentication."""


@auth.command()
@click.option("--token", default=None, help="API token (prompts if not provided).")
def login(token):
    """Store your YNAB API token."""
    if not token:
        token = click.prompt("Enter your YNAB API token", hide_input=True)
    keyring.set_password(KEYRING_SERVICE, KEYRING_USERNAME, token)
    click.echo("Token saved.")


@auth.command()
def logout():
    """Remove stored API token."""
    try:
        keyring.delete_password(KEYRING_SERVICE, KEYRING_USERNAME)
        click.echo("Token removed.")
    except keyring.errors.PasswordDeleteError:
        click.echo("No token found.")


@auth.command()
def status():
    """Show authentication status."""
    token = keyring.get_password(KEYRING_SERVICE, KEYRING_USERNAME)
    if token:
        click.echo(f"Authenticated (token: ...{token[-4:]})")
    else:
        click.echo("Not authenticated. Run 'ynab auth login' to set up.")
