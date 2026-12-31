# AI Native Development Workflow

**Describe the product and the outcome you want.** AI Native gives your coding assistant one way to plan, implement, test and verify a feature across the interface, frontend, backend and data store. Everyone can check the same user action against the same expected result.

[Main guide](README.md) · [简体中文](README.zh-CN.md) · [Agent instructions](SKILL.md) · [MIT license](LICENSE)

## 1. Install or reference the skill

- Run `git clone https://github.com/lilinping/ai-native-development-workflow.git` or use your Git client.
- If you download the ZIP, unzip it and rename `ai-native-development-workflow-main` to `ai-native-development-workflow`.
- Place that folder in the skills directory your assistant uses, or give it the path directly. Check for `<skills-dir>/ai-native-development-workflow/SKILL.md` with no extra folder around it.
- Ask the assistant to read the file and the guide for your task. Automatic discovery depends on your tool.

## 2. Give the agent four inputs

State the user’s goal, the starting project, the permitted environment and the result you expect. You can start a new project or continue work in an existing one.

> Read `ai-native-development-workflow/SKILL.md`. For a new product, compare two designs and implement the first complete user action. For an existing product, reproduce the problem in the current version and build on what already works. Test the outcome in an isolated copy. Give me the changes, test results and rollback instructions. Ask before publishing.

## 3. Know what to expect

| Stage | What you can review |
| --- | --- |
| [Choose a design](references/zero-to-one.en.md) | The user’s goal, assumptions, design alternatives and interface states. |
| [Build the feature](references/work-sheet.en.md) | The working screen, the API it calls, permissions and how data is saved. |
| [Test failures](references/pitfalls.en.md) | What happens after a lost response, a retry, a refresh and a new session. |
| [Check the release](references/playbook.en.md) | The approved destination, exact version, observed user result and rollback point. |

For [mini apps](references/mini-app.en.md), report browser emulation and tests on the actual host device separately.

<a id="4-try-the-runnable-example"></a>
## 4. Check the result in your project

Open the screen a user will see and perform the agreed task. After a write, reopen the record in a fresh session. If a response was lost, check the original before trying again. Record the tested build, the environment and any steps you could not verify.

[See the projects and results](README.md#projects-that-used-the-workflow)
