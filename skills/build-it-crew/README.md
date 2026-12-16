# Build It Crew

Bring one crew into an existing build or take a new request from agreement to independent acceptance. The parent coordinates. Four separate workers plan, build, test and approve. The skill contains instructions and local helpers. Your agent host supplies the workers and tools.

Before each stage, a fresh read-only agent checks which installed skills can help. The lead verifies the choices and passes them to the worker. For example, QA might use a browser testing skill to check a saved purchase after restart. If no skill fits, record why and continue. A failed inventory check leaves that stage open. See [stage routing](references/routing.md).

## Install

Copy this entire `build-it-crew` directory, with `SKILL.md` at its root, into a supported personal skills directory. For Codex use `~/.agents/skills/build-it-crew`. For a Claude Code trial use `~/.claude/skills/build-it-crew`. Back up an existing copy first. Open a fresh session. Verify the skill name and resolved path in the host's skill list before relying on discovery. In Codex invoke `$build-it-crew`, or use the host's explicit skill command. Reading [SKILL.md](SKILL.md) directly can support manual use when discovery is unavailable. No predecessor installation, network service, key, special settings or hooks are required. Store project configuration and private preferences outside this folder.

The selector is included. Use a host with independent workers and live skill discovery. In Codex, check the trusted CLI on your PATH and run `python scripts/catalog.py --cwd "<project folder>"` from this folder with Python 3.9 or later. Require a zero exit code and confirm the output lists enabled skills for that project. If discovery reports errors, resolve them and retry before selecting skills. It contains local paths, so keep it private. On other hosts, use their equivalent live inventory. Selection runs as part of Crew’s instructions each time the lead delegates work. Installing the folder does not intercept other conversations.

Before an update, finish or checkpoint active runs. Install a complete replacement, verify the resolved copy, rerun the examples and check optional hook versions. To revert, restore the prior directory and verify it. Before removing an installation, reconcile pending runs and undo only its optional hooks with explicit permission. Keep project evidence.

## What to check on each host

| Capability | Probe | If absent |
|---|---|---|
| Delegation | List actual worker models and tools, launch distinct workers and verify IDs and contributions | Use separate waves or an authorized independent review route. Missing independence prevents closure. |
| Native goals and messages | Read current goal and confirm a test handoff | Use the architecture record and acknowledged relays during active sessions. No background guarantee. |
| Repository, display, browser and service | Confirm permissions, disposable data, entry point and exact revision | Hold missing checks. Record permitted observations and proposed edits. |
| Python 3.9+ standard library | Run `python scripts/clock.py --help` and the other helpers with `--help` | Use manual records, time and acceptance checks. For routing, the host must still provide a complete live inventory. |
| Codex compaction hooks | Check profile, local status, native listing and trust separately | Follow [manual recovery](references/recovery.md). No automatic setup. |

Verify every target independently. Native Claude behavior, automatic resumption and cross-host parity require their own trials. No agent host can be assumed to support every feature. The clock is cooperative and the review checker only checks records.

## Try it

- **New build.** “Use Build It Crew for a regular test build. Show a vehicle grid, let me buy a truck and keep the choice after restart. Use disposable data only.” Review the [configuration](references/kickoff.md), challenge a purchase-only plan, then give Go. Verify that a working dropdown fails and a repaired grid passes [independent review](references/acceptance.md).
- **Join a build.** “Watch the open checkout repair for 15 minutes. Keep the builder working. Report only.” Give the approved journey and target. Use [timing](references/timing.md) to reserve handoff time. A fix arriving after cutoff remains pending.
- **Service recovery.** “Resume the counter service from its waiting handoff.” Verify that the named hold has cleared. Reconcile the prior operation before retrying. Read the count after restart and confirm there was no duplicate increment. Preserve the existing goal and deadline.

[Run a round](references/operations.md) · [Keep a project record](references/record.md) · [Recover a run](references/recovery.md)
