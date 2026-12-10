# Compaction recovery

Use the architecture record for durable decisions and acceptance evidence. Keep a short Markdown handoff for the next model step.

## Save one handoff per live thread

Use the Codex home of the agent doing the work (`CODEX_HOME` when set, otherwise `~/.codex`). Save to `build-it-checkpoints/<thread-id>.md` using the verified current thread ID. Write the file atomically and check it can be read. The first two nonblank lines must be `# Build It handoff` and one of `Status: active`, `Status: waiting`, or `Status: complete`.

Use the installed Handoff skill if available, or write the same facts directly. Link the architecture record, accepted outcome and target, Goal, phase order, worktree and ticket IDs, last verified evidence, unfinished assignments with worker IDs and output locations, and any holds. Give the lead one exact next action. Redact credentials and sensitive details.

Save before assigning work or starting a long operation. Refresh when worker assignments, results, holds, or the next action change. On hosts without a verified thread ID or suitable local profile, keep the checkpoint in the architecture record. In a new thread, verify the source handoff and create a checkpoint under the new thread ID.

## Check the current host and ask before setup

Check once per build and Codex home, and check again when the host changes. On a local Codex runtime with Python 3.9 or later, run this read-only command from the installed skill directory, using the host's Python command:

```sh
python scripts/setup_compaction.py status
```

Check loaded definitions and trust in Codex Settings → Hooks or through the native hook listing when available. A `configured` result from the helper confirms its local definitions, while Codex reports actual load and trust. If equivalent trusted hooks already exist in another configuration layer, use those rather than adding a second pair. If the profile cannot be inspected, report setup as unverified. If hooks are unavailable, use the handoff when the session resumes.

If setup is needed, ask whether to configure it for this machine or continue with the saved handoff alone. Explain that it will add two user-level hooks and may require trust review in Codex. Record the user's choice and avoid repeating the offer after compaction in the same build. Only after affirmative approval, run:

```sh
python scripts/setup_compaction.py install --confirmed
```

The helper adds or refreshes its pair in `hooks.json`, carries forward other definitions, saves a backup of the existing file, and installs its versioned local handler. Run setup while other editors and tools are finished changing the same hook file. Codex may ask the user to trust **Saving the Build It handoff** and **Recovering the Build It handoff**. Preserve that trust boundary. If only trust is pending, point the user to those entries. Read back the hook listing after setup. To undo this setup, remove only the two Build It definitions, or restore the backup after checking that doing so preserves later hook changes.

`PreCompact` snapshots the existing handoff for manual and automatic compaction. `SessionStart` with source `compact` supplies its path to the lead for the next model step. The hooks use the current thread ID, stay quiet for ordinary chats or completed builds, and pass no handoff contents in hook output. The lead honors waiting states. A native Goal supplies continuation across turns when the runtime supports it.
