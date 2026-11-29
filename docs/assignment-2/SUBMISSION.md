# Assignment 2 — submission access

Student: Adria Fijo Garriga · IE username: afijo.ieu2024

| Item | Public access |
|---|---|
| Repository | [AFG64/assignment_1_Adria_Fijo](https://github.com/AFG64/assignment_1_Adria_Fijo) |
| Graded source | [submission tag](https://github.com/AFG64/assignment_1_Adria_Fijo/tree/submission) |
| Full graded SHA | [Resolve the tagged commit](https://github.com/AFG64/assignment_1_Adria_Fijo/commit/submission) |
| Report PDF | [Five-page report](../../output/pdf/picky-assignment-2-report.pdf) |
| Report in browser | [HTML report](REPORT.html) (download/open locally for the rendered version) |
| Live Picky UI | [Open Picky](https://afijoieu2024ui.z28.web.core.windows.net) |
| Live UI version | [release.json](https://afijoieu2024ui.z28.web.core.windows.net/release.json) |
| Restaurant health/version | [Own SQL health](https://afijo-ieu2024-restaurants.wonderfulsmoke-a09dc47c.francecentral.azurecontainerapps.io/health) |
| Dining health/version | [Own SQL health](https://afijo-ieu2024-dining.wonderfulsmoke-a09dc47c.francecentral.azurecontainerapps.io/health) |
| Migration and failure evidence | [Evidence index](EVIDENCE_REVIEW.md) |
| Pipeline history | [GitHub Actions](https://github.com/AFG64/assignment_1_Adria_Fijo/actions) |
| Decisions and AI contribution | [ADR](../../ADR.md) · [AI_USAGE](../../AI_USAGE.md) |

The repository and report require no GitHub invitation. Both professors have
Reader on the personal Azure resource group, as recorded in the evidence. The
public demonstration contains synthetic data; do not upload real personal bills.
After idle, allow the services/SQL to resume and use the UI's Retry control.

The report records the verified implementation and historical migration capture
SHAs. The `submission` tag resolves to the final graded main commit. The full SHA
submitted to Blackboard must equal that tag and the deployed UI/API versions.
This stable link avoids changing a committed report merely to embed the hash of
the commit containing that same report.

## Process limitations

Student review and publication were authorized on 29 November 2026. AI drafting
is disclosed; review does not imply independent authorship or that the student
personally ran every check. Two historical requirements remain unsatisfied:

- A2 ADRs 6–10 do not span three actual commit dates.
- The saved complete workflow audit has 29 successful attempts and no genuine
  failed-and-fixed workflow evidence. Later publication runs are separate from
  that dated inventory. Local failure tests are not failed CI runs.

No course waiver is claimed. Keep the live system available through grading and
complete the written comprehension check.
