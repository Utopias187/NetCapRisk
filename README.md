# NetCapRisk

A small Python CLI tool that models end-to-end throughput and highlights capacity bottlenecks that become risk points under load (e.g., DoS-style traffic growth).

## Why this exists (security angle)
When traffic spikes (legit or malicious), shared links become bottlenecks. This tool helps you:
- identify bottlenecks quickly
- see how per-flow throughput collapses as N grows
- flag low headroom conditions that are “DoS-prone”

## Features
- Single path throughput + bottleneck detection
- Fair-share backbone modeling (per-flow throughput vs N)
- Efficiency-adjusted link capacities (WiFi/overhead/congestion)
- DoS sweep mode with headroom + risk flags
- Optional JSON output for automation

## Install

You need Python 3.9 or newer. From the project folder:

```bash
python -m venv .venv
# Windows: .\.venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Use

See what happens to a 1,000 Mbps backbone as more 100 Mbps senders join:

```bash
netcaprisk dos --rs 100 --rc 100 --backbone 1000 --N 5 10 50 100
```

```text
N_flows | per-flow (Mbps) | total (Mbps) | headroom | severity | risk
------------------------------------------------------------------
     5 |      100.0000 |    500.0000 |   0.500 |    OK    | -
    10 |      100.0000 |   1000.0000 |   0.000 | CRITICAL | low_headroom
    50 |       20.0000 |   1000.0000 |   0.000 | CRITICAL | low_headroom,dos_prone
   100 |       10.0000 |   1000.0000 |   0.000 | CRITICAL | low_headroom,dos_prone
```

| Command | What it answers |
|---|---|
| `netcaprisk single` | How fast is one path, and which link holds it back? |
| `netcaprisk fair` | How much does each flow get when they share a backbone? |
| `netcaprisk effective` | What do the links deliver after real-world losses? |
| `netcaprisk dos` | At what load does the backbone run out of room? |
| `netcaprisk assess --input examples/sample_config.json` | All of the above, from a settings file |

Add `--json` to any command for machine-readable output, or `--help` to see its options.

## Test

```bash
python -m pytest
```

## What it doesn't do

This is a simple model for learning and rough planning. It assumes flows share a link equally, and it doesn't measure or send real network traffic.
