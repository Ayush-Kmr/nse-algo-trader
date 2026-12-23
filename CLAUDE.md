# nse-algo-trader — notes for Claude

## Project skills (`.claude/skills/`)

- **NSE analysis frameworks** (from Bhala-Srinivash/nse-trading-skills, MIT): `nse-trading-toolkit` (orchestrator), `technical-analysis`, `multi-timeframe-analysis`, `rsi-divergence`, `fibonacci-trading`, `stop-loss-strategies`, `trailing-stops`, `position-sizing`, `risk-reward-ratio`. Prompt-only, no code.
- **Audit skills** (from tradermonty/claude-trading-skills): `backtest-expert`, `edge-strategy-reviewer`, `residual-edge-analyzer`, `signal-postmortem`, `drawdown-circuit-breaker`, `pre-trade-discipline-gate`, `position-sizer`, `trade-performance-coach`.

## Rules when using them

- Charges: use this repo's AngelOne cost model, not the toolkit's "~0.1% for delivery" rule of thumb. Intraday charges have been about 2x the gross loss here.
- Any setup the frameworks suggest (divergence, fib, MTF confluence...) counts as a hypothesis. It must clear `python -m algo signals` (beat +0.28R gross) before it goes near the engine. See docs/RESEARCH_LOG.md.
- Data: Yahoo `.NS` symbols or SmartAPI candles. The Groww MCP the toolkit mentions is not configured (it can place orders on a real account).
- Analysis output is never a buy/sell recommendation. The engine is PAPER only.

## Kite CLI market posts (local Mac)

- `scripts/kite_market_post.py` reads quotes with Zerodha's official `kite` CLI and posts them through `telegram-post.yml`. No flags = preview only.
- launchd on the Mac, Mon-Fri: login check 09:05, posts 09:20 / 12:30 / 15:35 IST. Log: `~/Library/Logs/kite-market-post.log`.
- Decision (2026-12-23): market data only. Actions logs here are public, so never send holdings, orders, P&L or funds this way.
- Kite sessions expire about 06:00 IST daily; the user signs in with `kite auth login`. Claude never does it.
- Pending on the user: first login, then check the first real post.

Session log
- 2026-12-23: installed Kite CLI 0.2.8 and its Claude skill, added the market post script and schedule; not yet run with a live session.
