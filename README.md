# Agent Workflow Skills

Small workflows for working with AI agents alongside [Superpowers](https://github.com/obra/superpowers). Start with **Do You Understand**, **Complete List**, and **Concise List** if you want help aligning on the task and getting a usable answer.

## Install

Each folder in [`skills/`](skills/) holds a `SKILL.md` and any supporting files it references. Copy the entire skill folder so relative links continue to work. Ask your agent to inspect the repository and install the skill folders you want into its supported skills directory. For a Codex project, put the folders in `.agents/skills/` at the project root. Keep existing skills with the same name until you have reviewed the differences.

For example, `.agents/skills/do-you-understand/SKILL.md` is the project installation path for **Do You Understand**. Start a fresh session if your agent needs to reload its catalog, then ask it to use the skill by name. Most skills consist of Markdown instructions. Sync Skills includes a helper that uses Python 3 and Git.

For a skill-only Ask MRI install, copy its core instructions and references and choose any optional tools separately. [Ask MRI installation options](skills/ask-mri/README.md)

## Skills

| Skill | When to use it |
| --- | --- |
| [Ask MRI](skills/ask-mri/README.md) | Learn from historical Windows technician workflows, design original diagnostics, or pick tools from the optional utility library. |
| [Ask Builder](skills/ask-builder/README.md) | Evaluate an idea, review a product, or verify an authorized change. Includes an optional named Codex agent. |
| [Builder’s Lens](skills/builders-lens/) | Run a five-perspective review or coordinate a project from alignment through handoff. [Package licenses](skills/builders-lens/LICENSE.md). |
| [Builder’s Domain Expert](skills/builders-domain-expert/SKILL.md) | Choose a domain expert, proof, deliverable, staffing, and session mode, then wait for confirmation before work begins. [License](skills/builders-domain-expert/LICENSE.md). |
| [Builder’s Domains](skills/builders-domains/SKILL.md) | Describe an ideal in a field, compare domains for an idea, choose specialist roles, or use a domain prompt. [License](skills/builders-domains/LICENSE.md). |
| [Common Procedure](skills/common-procedure/SKILL.md) | Create an illustrated PDF that shows how to complete an everyday task in an existing product. |
| [Showcase](skills/showcase/SKILL.md) | Compare visual treatments for a character or collection and assemble an exact-size print proof. Install the full folder for the atlas and renderer. |
| [Visual Design](skills/visual-design/SKILL.md) | Inventory an app or book, choose a treatment in chat, reuse saved designs, and inspect the rendered result. |
| [Critique](skills/critique/SKILL.md) | Decide what to examine, how to critique it, and how far to go. |
| [Visual Critique](skills/visual-critique/SKILL.md) | Name what feels off about a visual design and check how a built change fits the rendered site. |
| [Coming to Terms](skills/coming-to-terms/SKILL.md) | Understand what important words mean in context, why people use them that way, and what that changes about the question. |
| [Do You Understand](skills/do-you-understand/SKILL.md) | Check the agent's understanding and agree on next actions. |
| [Dingus](skills/dingus/SKILL.md) | Pause after a material wrong turn, diagnose the mismatch, agree on a recovery and verify the repair. |
| [Engineering Proof](skills/engineering-proof/SKILL.md) | Reverse engineer a system, feature, or function into an illustrated reference PDF and an editable rebuild framework. |
| [Post-AI Expert](skills/expert-post-ai/SKILL.md) | Assess AI readiness, review agent permissions and output quality, and troubleshoot AI workflows. |
| [Post-Quantum Expert](skills/expert-post-quantum/SKILL.md) | Plan a post-quantum cryptography migration, verify what a connection protects, and troubleshoot compatibility. |
| [Build It Crew](skills/build-it-crew/README.md) | Coordinate planning, implementation, QA and independent acceptance. A fresh selector checks available skills at each stage. Install the whole folder, including the Python helpers. |
| [Build It](skills/build-it/SKILL.md) | Choose the build team in two alignment rounds, then carry every ticket through verified delivery. Includes native Codex Goals and optional compaction recovery. |
| [Build Debt](skills/build-debt/SKILL.md) | Trace an early choice to later rework, or a recurring burden to the people carrying it. |
| [Gap Review](skills/gap-review/SKILL.md) | Choose review angles, find meaningful omissions, research remedies and verify in-scope fixes during an authorized build. |
| [Complete List](skills/complete-list/SKILL.md) | Account for every distinct item within an agreed scope. |
| [Concise List](skills/concise-list/SKILL.md) | Turn an answer into short bullets while preserving meaning. |
| [Prompt Engineer](skills/prompt-engineer/SKILL.md) | Turn a brief into a copyable prompt after aligning on the system, decisions and checks. Install the full folder for its example. |
| [Sync Skills](skills/sync-skills/SKILL.md) | Sync skill editions privately, review authorized public releases, and install on compatible local agents. |
| [Recap](skills/recap/SKILL.md) | Pick up where you left off, recover the reason for a decision, or see what changed since the last recap. |
| [Where Are We?](skills/where-are-we/SKILL.md) | Zoom out to the current milestone, completed and remaining tasks, and the main goal. Pair with Checklist for ongoing progress updates. |
| [Checklist](skills/checklist/SKILL.md) | Track work and report observed progress. |
| [Lookout](skills/lookout/SKILL.md) | Watch a chat or handoff against the user's latest request, or capture reusable skill feedback. Install with Catch Me Up for the intent review. |
| [Catch Me Up](skills/catch-me-up/SKILL.md) | Reconstruct a project brief, list what it needs, and survey competing products. Install with Competitors. |
| [Competitors](skills/competitors/SKILL.md) | Build a sourced inventory of products to study for features, design, or marketing. |
| [What's Next](skills/whats-next/SKILL.md) | Resume work from the most recent verified checkpoint. |
| [Go Get Context](skills/go-get-context/SKILL.md) | Gather the workspace evidence that changes the task. |
| [What Skills Should I Use?](skills/what-skills-should-i-use/SKILL.md) | Choose available skills or complementary pairs for a job. |
| [Review](skills/review/SKILL.md) | Choose a review method and check a deliverable against evidence. |
| [Handoff and Continue](skills/handoff-and-continue/SKILL.md) | Move work to a new chat or prepare a handoff packet. |
| [Auto Grill](skills/auto-grill/SKILL.md) | Have the current agent challenge its own plan or design. |
| [Grill for Truth](skills/grill-for-truth/SKILL.md) | Interview someone to reconstruct an event or test an explanation. |
| [Deep Thinking](skills/deep-thinking/SKILL.md) | Examine a question through several lenses in one agent session. |
| [Council](skills/council/SKILL.md) | Compare independent perspectives and examine disagreements. |
| [Roundtable](skills/roundtable/SKILL.md) | Choose a roster and agenda, run one or more six-hat rounds, and save a traceable proposal. Install with `ask-debono` for the phase choices. |
| [Guided thinking sessions](skills/ask-debono/SKILL.md) | Apply [19 methods](skills/ask-debono/references/method-catalog.md) from Edward de Bono’s work to a decision, solo or with a group. Run a timed or regular session. Install the entire `ask-debono` folder. Only the optional clock needs Python 3.8+ (standard library). |
| [Build a Framework](skills/build-a-framework/SKILL.md) | Create, adapt, apply, and test a reusable framework for a real case. |
| [Best Practices](skills/best-practices/SKILL.md) | Find a few evidence-backed practices that fit the situation. |
| [Roleplay](skills/roleplay/SKILL.md) | Rehearse a conversation one turn at a time. |
| [Design Wayfinder](skills/design-wayfinder/SKILL.md) | Co-design an interface one inspectable decision at a time. |
| [Concept Proofs](skills/concept-proofs/SKILL.md) | Show the proposed product journey before implementation. |
| [Learn and Apply](skills/learn-and-apply/SKILL.md) | Practice a technique and capture verified, reusable guidance. |
| [Interleaving](skills/interleaving/SKILL.md) | Practice a subject with comparisons, application, and feedback. |
