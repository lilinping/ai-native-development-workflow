# Mini apps: develop for the actual host

**Start from the current real project.** Verify ownership, checkout, commit, host entry point, intended environment and acceptance receipts separately. Cached output or a local build is not evidence for a current device run or a platform release. Pick one host and one real action before adding a second platform.

| Host | Development path | First meaningful proof |
| --- | --- | --- |
| Telegram | Reuse a web frontend if appropriate, and isolate the Telegram bridge. Test the exact menu or deep link and the authenticated test service, not just the site URL. | Genuine host opens the correct route and establishes the expected isolated session |
| WeChat, Alipay or another native mini-app host | Check the target account and tools, platform app permissions, request domains, build target, distribution and review stages. Share domain logic, not assumptions about the SDK. | Correct platform artifact previews; authorized device validation and version receipts follow separately |

## Make one vertical slice
- Compare two entry paths or layouts, with no-host, loading, cancel, weak-network, empty, back and recovery states. Include keyboard and safe-area effects on the target device.
- Keep host readiness/authorization separate from UI and domain logic. Use a clearly enabled fixture when the host is absent. Validate platform credentials server-side by the platform's official process; a client-sent user identity alone is not authorization.
- Map artifact and entry → host test app/account → service route → isolated database. Confirm the actual preview request destination and scope, not its label. Check retry and repeated entry, account changes and fresh-context readback against isolated data.

## Record what was actually tested
1. Build and run the platform tool; ordinary browser and simulator checks are limited.
2. Verify isolated backend rules, one intended write, no unintended write, retries and readback.
3. Open the exact link in the real test host on a device; test authorization cancellation, background/return, keyboard, weak network and reopening. Record platform/client/build.
4. Treat upload, review, release and target verification as separate milestones. Check current platform limits and permissions, with a verified rollback and compatible data. If release is unauthorized, rehearse only.

Fictional start: a visitor follows a host link to register for an exhibition session. Choose one host, use synthetic accounts, make duplicate requests for the same user/session create one record, and independently reopen to verify the result. Do not connect a real account or publish merely to complete a demo.

Official references: [Telegram Mini Apps](https://core.telegram.org/bots/webapps), [WeChat developer docs](https://developers.weixin.qq.com/miniprogram/dev/framework/), [Alipay developer docs](https://opendocs.alipay.com/mini).
