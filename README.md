# Climate Command-Line Tool

Here is a 3-sentence introduction:

Monitor the changing climate from your terminal with this simple yet powerful command-line tool. With subcommands for temperature and CO2 data, you can easily access time series information on global warming trends. Built in pure Python for maximum portability and maintainability, this tool is perfect for anyone who wants to stay informed about the state of our planet.

## What makes it unique

Combines temperature and CO2 time series with a zero-dependency CLI with subcommands and rich terminal output — a niche where few ready-made tools exist.

## Features

- **`climate_cli/cli.py`** — Command-line interface entry point and subcommand definitions
- **`climate_cli/models.py`** — Data models for temperature and CO2 time series data
- **`climate_cli/repositories.py`** — Data repository classes for loading and storing data
- **`climate_cli/services.py`** — Business logic services for processing and manipulating data
- **`climate_cli/output_formatters.py`** — Rich terminal output formatters and renderers
- **`climate_cli/tests.py`** — Unit tests for the command-line tool

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/climate-cli.git
cd climate-cli

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
climate-cli/
├── climate_cli/
│   ├── cli.py
│   ├── models.py
│   ├── repositories.py
│   ├── services.py
│   ├── output_formatters.py
│   ├── tests.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **climate** · Archetype: **cli** ·
Built autonomously by JARVIS on 2026-07-18. MIT licensed.
