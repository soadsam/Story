# GitHub pull request ownership

This is the repository owner's standing rule for every GitHub repository they own or manage.

- Agent threads may implement authorized work, create branches, commit, push a feature branch, open/update a PR, and collect evidence. Agent threads must never merge any PR, including their own work or another thread's PR. Do not enable auto-merge, enqueue a merge, use a different identity, or direct-push PR changes to a target branch to evade review.
- Submit the PR URL, latest head commit, summary of changes, required evidence and check status to the repository owner or their Dot for independent review. Leave the PR open. Only the owner's Dot is authorized as an agent to review and merge qualifying submitted PRs; human owners retain their authority.
- The Dot must independently review the latest diff/head, applicable repository requirements and existing GitHub checks/protections; leave the PR open and identify the blocker if anything is missing or fails. This rule supersedes any previous individual-agent merge permission.

## Engineering workflow

Adapted from Lauren Tan's [pstack principles](https://github.com/cursor/plugins/tree/main/pstack), applied regardless of model/provider.

- Establish the actual current behavior and reproduce failures before editing. Agree on a checkable goal and test the smallest coherent change; remove redundant complexity instead of adding speculative code.
- Prefer a reliable test or tool over repeated manual instructions. Keep tests focused on observable behavior; run the real entry point where feasible, and report what the checks do not cover.
- Make each branch/PR one verifiable unit. Provide the exact commit, evidence, passing/failing checks and limits. Preserve the repository's merge ownership rules above. Do not weaken a failing check just to make it pass.

### Verification

Run `python checks/verify.py` from any directory (Python 3.10+). It validates all numbered chapters as non-empty UTF-8 text, checks continuity and rejects NUL bytes, and does not change them. A missing/empty chapter fails. This is a content integrity check, not a writing-quality assessment; read revised chapters for continuity and get human review.

In the handoff, name the principle that changed a concrete decision. Keep the scope and worktree isolated; recurring lessons become checks rather than extra prose.
