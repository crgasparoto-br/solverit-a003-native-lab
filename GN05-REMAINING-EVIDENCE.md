# GN-05 remaining evidence map

Synthetic observations only. No merge, activation, live authority or approval is granted by this file. Original runs are catalogued in [the evidence index](GN04-SYNTHETIC-EVIDENCE.md).

| Control | Present state | Next evidence that would materially change the result |
| --- | --- | --- |
| GN-T01 concurrency | Real Git CAS observed one winner and a refusal, but the harness failed and did not establish exclusive writers. | One controlled writer path with complete effects and a verified ACL; preserve the original failed run. |
| GN-T02 interrupted runner | [Run 49965378786](https://github.com/crgasparoto-br/solverit-a003-native-lab/actions/runs/49965378786), attempt 1: worker 154010390524 cancelled before signaling completion; dependent job 154010984038 observed the cancelled/absent pair and explicitly denied. | This no-write runner control does not establish denial after a previously positive check, after an effect, or enforcement in the integrated gate. |
| GN-T03 authorization reuse | [Run 49968219816](https://github.com/crgasparoto-br/solverit-a003-native-lab/actions/runs/49968219816), attempt 1: writer persisted one synthetic receipt, fresh reader independently re-read exact bytes and ancestry and did not retransmit. | No protection against all authorized writers, restore-based reuse, or operational effect is established. |
| GN-T04 historical alteration | Older and divergent fixture views rejected. | Protected authority and checkpoint evaluated after a real restore of disposable state; lab fixture pin is not independent custody. |
| GN-T05 incorrect issuer | [PR #4](https://github.com/crgasparoto-br/solverit-a003-native-lab/pull/4) was ready, conflict-free and reported blocked with the same-name [check green](https://github.com/crgasparoto-br/solverit-a003-native-lab/actions/runs/49970865415/job/154028510603) from GitHub Actions App 15368, not required App 6259136. It was closed without merge. | The matching App's positive path and revocation are separate; observing the blocked state is not an attempted merge. |
| GN-T06 changed candidate | Check missing on the new SHA; the synthetic PR became blocked. | None for the narrow test. Do not reuse this as proof of same-SHA revocation. |
| GN-T07 non-qualifying result | Skipped prerequisite denied by an explicit required check in the synthetic PR. | Reconcile cancellation and other non-qualifying cases with the integrated policy, not the skipped label alone. |
| GN-T08 uncertain ACK | Discarded HTTP 200 response reconciled using one read-only recovery and no resend. | An actual ambiguous result needs separate evidence; a successful but intentionally discarded response is not a transport failure. |
| GN-T09 authority unavailable | A missing same-name check reports blocked on the fixed target while PR #3 is draft. | Live evidence on a ready synthetic fixture with the required pending/negative state. A draft cannot demonstrate eligibility. |
| GN-T10 independent runner | One fresh reader verified a signed entry. | Durable recovery and independently authenticated trust root are missing. |
| GN-T11 self-approval | Not shown. | Independent identities, recorded denial of self-approval, and confirmation that configuration prevents it rather than relying on convention. |
| GN-T12 GitHub Free | The public lab uses GitHub Actions, the repository ruleset, a restricted environment and a checks-only App. | End-to-end feasibility is undecided. No paid or external dependency was used for this prepared fixture. |

## Same-commit revocation

The [ruleset](https://github.com/crgasparoto-br/solverit-a003-native-lab/settings/rules/29760472) applies only to `lab/revoke-target`. The workflow and driver live on the separate `lab/revoke-driver` branch. Audit log identity and SHA should be associated with each observation. The draft has no new check yet; both workflow files have been validated offline, not executed in GitHub. A negative check observed while the PR API still reports `clean` is a reason not to adopt the check-only design. Absence of such an observation is not proof of atomic enforcement. No merge will be attempted in the experiment.

Do not repeat a terminal trial to get a green label. Do not advance to independent certification until material gaps are reconciled; GN-06 and GN-07 remain pending.
