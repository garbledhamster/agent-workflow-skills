# Ask Builder

Use Ask Builder to decide whether an idea is worth testing, review an existing product or carry an authorized change through verification and support. The direct skill stays in the current chat.

## Install and try it

Copy this folder to your supported skills directory. For a personal Codex installation, use `~/.agents/skills/ask-builder/`. Start a fresh session and try:

    $ask-builder Review a print shop's shift handoff. The counter worker clips a handwritten slip to each folder. Would a tablet be worth trying?

The optional named Codex agent uses that personal skill installation. Copy [agents/ask-builder.toml](agents/ask-builder.toml) to `~/.codex/agents/ask-builder.toml`, keeping any existing customizations. In a fresh local Codex session, ask it to assign one **ask-builder** agent a specific task. For example:

    Assign one ask-builder agent to review this shift handoff. Read only the supplied brief. Return a recommendation, the evidence it depends on and one trial the operator could run.

Both entries read [the same method](references/builder-method.md). The role needs a Codex host that supports selecting custom agents by name. Other Builder methods mentioned in the reference are optional. The included [memory template](MEMORY.md) contains no cases. Keep any authorized continuity in your local installation, outside a public checkout.
