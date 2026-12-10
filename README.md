# habitlog

A habit tracker that fits in one file. No account, no app, no cloud. Log a habit, see your streak and the last 14 days.

```bash
python habitlog.py done walking
python habitlog.py done reading --date 2026-12-09   # backfill
python habitlog.py status
```
```
reading            ........#######..###  streak 3  best 7
```
Your streak isn't lost just because you haven't logged *today* yet. Data: `~/.habitlog.json` (override with `HABITLOG_FILE`). Tests: `pytest`. MIT licensed.
