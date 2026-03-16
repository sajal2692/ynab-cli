# YNAB CLI

A Python command-line interface for the YNAB API. JSON output by default, rich tables with `--table`. Built for developers and LLMs.

## Installation

Requires Python 3.11+.

```bash
# Run without installing
uvx ynab-cli budgets list

# Install globally with uv
uv tool install ynab-cli

# Install with pip
pip install ynab-cli

# Install with Homebrew
brew install sajal/tap/ynab-cli
```

## Authentication

```bash
ynab auth login    # Store token in OS keychain
ynab auth status   # Check authentication
ynab auth logout   # Remove credentials
```

Or set the `YNAB_API_KEY` environment variable.

## Quick Start

```bash
ynab auth login
ynab plans list                      # Find your plan ID
ynab plans set-default <plan-id>     # Set it as default
ynab accounts list --table           # Start using commands
```

## Commands

### Plans

```bash
ynab plans list
ynab plans view [id]
ynab plans settings [id]
ynab plans set-default <id>
```

### Accounts

```bash
ynab accounts list
ynab accounts view <id>
ynab accounts create --name "Savings" --type savings --balance 1000.00
```

### Categories

```bash
ynab categories list
ynab categories view <id>
ynab categories create --group-id <id> --name "Subscriptions"
ynab categories update <id> --name <name> --note <note> --group-id <id> --goal-target <amount>
ynab categories view-month <id> --month 2026-03
ynab categories update-month <id> --month 2026-03 --budgeted 500.00
ynab categories create-group --name "Yearly Expenses"
ynab categories update-group <id> --name "Annual Expenses"
```

### Transactions

```bash
# List with filters
ynab transactions list --since 2026-01-01
ynab transactions list --account <id>
ynab transactions list --category <id>
ynab transactions list --payee <id>
ynab transactions list --month 2026-03
ynab transactions list --type unapproved

# CRUD
ynab transactions view <id>
ynab transactions create --account <id> --date 2026-03-16 --amount -25.50 --payee-name "Coffee Shop"
ynab transactions update <id> --amount -30.00 --memo "Updated"
ynab transactions delete <id>

# Import from linked accounts
ynab transactions import
```

### Scheduled Transactions

```bash
ynab scheduled list
ynab scheduled view <id>
ynab scheduled create --account <id> --date 2026-04-01 --amount -50.00 --frequency monthly
ynab scheduled update <id> --amount -60.00
ynab scheduled delete <id>
```

### Payees

```bash
ynab payees list
ynab payees view <id>
ynab payees update <id> --name "New Name"
ynab payees locations
ynab payees locations --payee-id <id>
ynab payees location <location-id>
```

### Months

```bash
ynab months list
ynab months view 2026-03-01
ynab months view current
```

### User

```bash
ynab user info
```

## Output

All commands return JSON by default. Use `--table` for formatted tables and `--compact` for minified JSON.

```bash
ynab accounts list                  # Pretty JSON
ynab accounts list --table          # Rich table
ynab accounts list --compact        # Minified JSON
```

Amounts are in dollars, not YNAB's internal milliunits. `--amount -25.50` means -$25.50.

## Global Options

| Option | Description |
|--------|-------------|
| `--plan <id>` | Override the default plan for this command |
| `--table` | Display output as a formatted table |
| `--compact` | Compact JSON output (no indentation) |

Plan resolution order: `--plan` flag > `YNAB_PLAN_ID` env var > config default.

## Configuration

Default plan is stored in `~/.config/ynab-cli/config.toml`:

```toml
default_plan_id = "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
```

## Rate Limits

The YNAB API allows 200 requests per hour per token. If exceeded, wait a few minutes before retrying.

## References

- [YNAB API Documentation](https://api.ynab.com)

## License

MIT
