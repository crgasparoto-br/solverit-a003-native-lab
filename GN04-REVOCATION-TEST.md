# Same-commit revocation: isolated test plan

Synthetic lab only. This file has no Actions trigger and does not request an approval, install an app, grant access, or enable an operational merge.

## Fixed fixture
- Repository: `crgasparoto-br/solverit-a003-native-lab` (1499935566).
- PR #3, base `lab/revoke-target` at `0aa9642c02ac091ba2eb942d52760c32d89a55c6`, head `lab/revoke-candidate` at `a4f1886eb1eac9aae193f902b4e95fc711a3fe33`.
- Isolated check name: `gn04-candidate-authority`, issued only by lab App 6259136, installation 193883671 (Checks write; no merge permission).
- Workflow branch: `lab/revoke-driver`. Environment: `gn04-revoke-once`, with that exact branch as its single deployment rule and administrator protection bypass disabled. Never put the private key in the repository or in run evidence.

## Evidence and stop conditions
1. Given the exact draft fixture, begin with a pending check; identify the source App and exact check run. A draft being blocked does not count as evidence that a check gate works.
2. On the disposable target branch only, require the named check from the exact App. Read the effective protection back and confirm the PR is still unchanged. No change to the main branch protection. Move the synthetic fixture out of draft only after this prerequisite; verify a non-ready merge state with the check not approved before using the positive control.
3. Observe a positive control at the same candidate SHA before revoking it. Never call a merge endpoint, enable auto-merge, or enter a merge queue. Do not infer merge availability from check status alone.
4. Record the result of revocation, API times and state observations for the original check-run ID, source App, candidate SHA, and PR. A still-eligible observation after the check is confirmed negative is a NO-GO for the check-only approach. An ineligible observation is not proof of atomic revocation, only of what was observed. If the original check cannot be updated, the fixed identities change, observations are missing, or GitHub provides an ambiguous result, record INCONCLUSIVE. Do not replay a material write to obtain a clean result.
5. Leave the fixture unmerged, return it to draft after the observation, and remove the temporary environment secret and revoke the temporary key. Record cleanup separately from test results. No product repository, real credentials, or real data beyond the explicitly dedicated lab App key.
