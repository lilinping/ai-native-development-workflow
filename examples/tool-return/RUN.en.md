# Run the synthetic tool-return project

Read the [design decisions](PLAN.en.md) first. This teaching example is not a production account or service. It binds only to loopback and uses an isolated role argument rather than a real login.

## API, SQLite and rollback
From this directory, use Python 3.10+ with SQLite:

```bash
python3 test_pilot.py --api-only
```

The script creates a disposable database and two local program configurations from the same source. It checks first write and readback, concurrent retries, v2 → v1 read-only rollback without losing data, switching back to v2, and a viewer role that cannot write. It does not test a browser or publish anything. Run without Python's optimization flag: assertions are part of the check.

## Manual UI
```bash
python3 app.py new-demo.sqlite staff
```

Open the printed loopback URL. The UI labels are Simplified Chinese: find asset T-04 (a drill), select “标记归还” (mark returned), then refresh and check “已归还 · 可借” (returned and available). Stop with Ctrl+C. Use a fresh empty DB for another run; never point it at an existing database.

## Optional browser test
Install or use an existing Python Playwright and matching supported Chromium in your test environment. If needed, set CHROMIUM to a working Chromium executable. Run `python3 test_pilot.py` for narrow layout, keyboard, refresh/new context and server-committed/response-dropped recovery checks where the browser runtime is available. API-only success is not evidence for browser success.

The browser check also drops both the response after a committed return and the next GET. It checks that “标记归还” is disabled while the outcome is unknown. “只查归还结果” then reads the original loan and confirms the single receipt. [See the two screen states](../../README.md#try-the-tool-counter).
