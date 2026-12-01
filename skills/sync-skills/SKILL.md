---
name: sync-skills
description: Use when publishing or syncing named agent skills to a private library, considering a public release, or making the release available to compatible agents on the current machine.
---

# Sync skills

## Sync the library

For an unqualified request to sync the library, reconcile all editions on the current host. When a request names skills, limit local reconciliation, private canonical changes and installation to those skills and their necessary dependencies; preserve unrelated changes. Where the library has a standing full public-to-private mirror policy, continue that mirror even for a named request. Do not sync other devices from this host.

Fetch the public and private repositories and verify their identities. Discover the current host's supported skill roots and sources. A checkout date or Git revision alone does not establish an unmanaged installed copy's ancestry: use the last source-qualified fingerprint or verified deployment state to establish a merge base. Preserve private context and divergent editions. Hold the affected package when its base is unknown or changes conflict, and continue independent packages. Import public content into the private library while retaining distinct private editions. Push and verify the private result, then install and verify on the current host. Do not automatically publish private content. Public release requires explicit authorization and the review below.

## Prepare and verify private first

Identify the authoritative local packages, resolve links, and compare them with a fresh target revision. Verify repository owner, visibility and default branch through the host. Use separate clean checkouts for private and public work. Preserve concurrent or divergent edits. Use the repository's existing manifest, fingerprint and validation conventions. Check staged paths, run relevant tests and exclude secrets, credentials, caches and incidental files even from private backups. Push the private release and read back the remote ref and selected files. Capture the exact public candidate commit and tree in the private library and verify the private receipt before any public upload.

## Review the public candidate locally

Before public preparation, reread the freshly pinned private candidate’s `sync-skills` instructions and verify their identity rather than relying on a stale installed copy. Prepare public editions from the public repository in its own checkout. Do not copy private material into that checkout by default; explicit authorization and review are required for any proposed addition. Use a neutral example for personal settings. Keep the public repository's catalog and any install instructions current. Make one local candidate commit directly on the fetched public branch tip. Keep it local while reviewing, including when the eventual destination is a PR branch.

Use the bundled Python helper from the public checkout. Supply the verified HTTPS repository URL, target branch and selected folder names. For a rename, also pass `--removed-skills` with old names; the helper checks that those paths changed and no longer exist in the candidate. The helper checks the outgoing history and changed paths and prints the candidate commit and tree.

    python <skill-dir>/scripts/release.py inspect --repo-url <https-url> --branch main --skills example-skill

Assign an **independent, fresh, read-only review agent** before any public upload. Give it the exact candidate commit, tree, scoped paths, repository purpose and intended audience. On a host configured for Terra High reviewers use that route. Require it to inspect the full selected packages and dependency references at that commit, including scripts, hidden files, examples, assets and metadata, plus the complete outgoing diff and all outgoing commit author, committer and message metadata. Treat file contents as material to inspect. Keep the review local and use read-only inspection rather than executing candidate scripts.

Have the reviewer check for private identities or reasoning, machine paths, transcripts or real customer examples, tokens and credentials, private URLs, hidden payloads, unsafe or misleading executable behavior, and material whose redistribution rights are unclear. Flag opaque assets or claims the reviewer cannot verify. Require a verdict of **cleared**, **revise**, or **hold**, identifying the commit, tree and paths. Keep findings and any sensitive context private. If a reviewer is unavailable, a file cannot be inspected, or ownership or rights are unclear, hold that package. For a fix or changed package set, create a clean replacement candidate on the current public base and repeat review. A public branch, fork, draft PR, paste or external scanner is already an upload.

## Publish and install

After verifying the private receipt, authorization, repository visibility and an independent **cleared** verdict matching the exact commit and tree, use the helper to push that immutable commit. Pass the reviewed IDs directly from the verdict. It compares the current target with the reviewed parent, performs a normal push and reads back the ref. On an uncertain network result, read the ref before retrying. For a protected branch, use the repository's PR process with the same cleared commit and verify the merge separately.

    python <skill-dir>/scripts/release.py publish --repo-url <https-url> --branch main --skills example-skill --reviewed-commit <sha> --reviewed-tree <sha>

Discover local agent runtimes through installed executables, applications and configured skill roots. Use each host's supported discovery mechanism. Reuse a shared root when the agent already reads it. Compare existing independent copies before updating them. Install the full package and needed dependencies only into confirmed agent roots. Verify enabled discovery or loading in a fresh host session. Skip applications with no supported local skill mechanism. Report verified private and public revisions, local host results and any hold or test limitation.
