# discord-account-generator

Generate deterministic synthetic account records for local parser fixtures and UI development. The command writes JSON or CSV to standard output or a file, which is useful when you need small, repeatable sample data without setting up an input dataset. It does not connect to Discord or create accounts.

Requires Python 3.13.

## Quickstart

No input files are needed; pass a positive `COUNT` on the command line.

```sh
python main.py 2
```

```text
[
  {
    "username": "fixture_0001",
    "email": "fixture_0001@example.invalid"
  },
  {
    "username": "fixture_0002",
    "email": "fixture_0002@example.invalid"
  }
]
```

## Usage

```text
python main.py COUNT [--format {json,csv}] [--output PATH]
```

`COUNT` must be a positive integer. `--format` accepts lowercase `json` or `csv` and defaults to `json`. Without `--output`, rendered data goes to standard output; with it, the command writes UTF-8 text to the given path.

Records have `username` and `email` fields. Usernames follow `fixture_0001`, `fixture_0002`, and so on; email addresses use the `example.invalid` domain. CSV output includes the `username,email` header.

<!-- updated: 2026-12-19 -->
