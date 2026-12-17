# Mintless

**A local-first MCP server that imports bank CSV exports, categorizes transactions with local rules, and exposes spend queries to agents with no Plaid or cloud banking API. For privacy-conscious users who want a personal finance assistant.**

Plaid and the cloud banking APIs it sits on mean your transaction history lives on someone else's servers, gets logged, and can be read by anyone with the right token. Mintless removes that: you drop a CSV export from your bank into a folder, and everything — parsing, categorization, querying — happens on your own machine. No account, no API key, no data leaving your computer.

## Example

<!-- A real command and its REAL pasted output. Run it first. -->

## Install

```bash
pip install -e ".[dev]"
```

## Usage

<!-- The 2-4 commands people actually need, one line each. -->

## How it works

<!-- 3-6 bullets: what it checks, computes or produces. -->

## Limitations

- **CSV formats vary.** Each bank exports its own dialect (headers, date formats,
  sign conventions). The parser handles the common shapes, but an unfamiliar
  export may need a small tweak to the header/date detection.
- **No bank sync, no Plaid.** Mintless only reads CSV files you export yourself.
  There is no live account connection, no OAuth, no polling.
- **Regex rules only.** Categorization is a list of regex patterns you write.
  There is no ML, no fuzzy matching, no learning from past categorizations.
- **Single currency, integer cents.** All amounts are stored as integer cents in
  one currency. Multi-currency accounts and sub-cent precision are not supported.
- **No budgets or alerts yet.** There is no budget tracking, no spending alerts,
  and no notifications. Spend queries are read-only.

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## License

MIT -- see [LICENSE](LICENSE).
