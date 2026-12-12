---
id: 7305d847a0
question: When I run my daily prediction script on the most recent date (today), it
  always outputs “0 trades” / no signals. Why does this happen and how should I handle
  it in production?
sort_order: 8
---

This is expected behavior, not a bug.

Why it happens on the most recent date
- `fwd_ret_Nd` is undefined on the last day because the future window hasn’t happened yet, so labels/targets can’t be computed for that date.
- Several features end up as `NaN` on the last date (typically anything that depends on future returns or rolling windows that can’t be computed yet).
- When your pipeline fills missing features with `0` (or a training mean), the model’s inputs for the latest date become “baseline-like,” so predicted probabilities cluster near the model baseline.
- If your trading rule uses a threshold (e.g. `prob >= 0.55`), this usually results in zero trades/signals for “today.”

How to verify
- Load today’s scored outputs and inspect the probability distribution for the last date.
- Check how many rows exceed your signal threshold for `date == max(date)`.

How to handle it in production
- Keep your trading logic strict (no trade when probabilities don’t clear the threshold), but add a fallback that still produces an actionable output.
- For example, always generate a “watchlist” by taking the top-N tickers by predicted probability, even if `signals` is empty. This is useful for manual review and for notifications (email/Telegram) so you’re not sending “0 signals” every day.

Implementation sketch (watchlist fallback)
- After scoring, compute:
  - `signals = scored[scored['prob'] >= SIGNAL_THRESHOLD]`
  - `watchlist = scored.sort_values('prob', ascending=False).head(WATCHLIST_N)`
- Save `signals` (if any) and always save/send the `watchlist` when `signals` is empty.