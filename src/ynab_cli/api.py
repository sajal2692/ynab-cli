from __future__ import annotations

import os
import sys

import click
import httpx
import keyring

BASE_URL = "https://api.ynab.com/v1"
KEYRING_SERVICE = "ynab-cli"
KEYRING_USERNAME = "api-token"


def get_token() -> str:
    token = os.environ.get("YNAB_API_KEY")
    if token:
        return token
    token = keyring.get_password(KEYRING_SERVICE, KEYRING_USERNAME)
    if token:
        return token
    click.echo("Error: No API token found. Run 'ynab auth login' or set YNAB_API_KEY.", err=True)
    sys.exit(1)


def resolve_plan_id(ctx: click.Context) -> str:
    from ynab_cli.config import get_default_plan_id

    plan_id = ctx.obj.get("plan_id")
    if plan_id:
        return plan_id
    plan_id = os.environ.get("YNAB_PLAN_ID")
    if plan_id:
        return plan_id
    plan_id = get_default_plan_id()
    if plan_id:
        return plan_id
    click.echo("Error: No plan specified. Use --plan, set YNAB_PLAN_ID, or run 'ynab plans set-default'.", err=True)
    sys.exit(1)


def request(method: str, path: str, *, ctx: click.Context | None = None, **kwargs) -> dict:
    token = get_token()
    if ctx and "{plan_id}" in path:
        path = path.replace("{plan_id}", resolve_plan_id(ctx))
    url = f"{BASE_URL}{path}"
    headers = {"Authorization": f"Bearer {token}"}
    params = kwargs.pop("params", None)
    json_data = kwargs.pop("json", None)
    resp = httpx.request(method, url, headers=headers, params=params, json=json_data, timeout=30, **kwargs)
    if resp.status_code >= 400:
        try:
            err = resp.json()
            detail = err.get("error", {}).get("detail", resp.text)
        except Exception:
            detail = resp.text
        click.echo(f"Error {resp.status_code}: {detail}", err=True)
        sys.exit(1)
    return resp.json()


def get(path: str, *, ctx: click.Context | None = None, **kwargs) -> dict:
    return request("GET", path, ctx=ctx, **kwargs)


def post(path: str, *, ctx: click.Context | None = None, **kwargs) -> dict:
    return request("POST", path, ctx=ctx, **kwargs)


def put(path: str, *, ctx: click.Context | None = None, **kwargs) -> dict:
    return request("PUT", path, ctx=ctx, **kwargs)


def patch(path: str, *, ctx: click.Context | None = None, **kwargs) -> dict:
    return request("PATCH", path, ctx=ctx, **kwargs)


def delete(path: str, *, ctx: click.Context | None = None, **kwargs) -> dict:
    return request("DELETE", path, ctx=ctx, **kwargs)
