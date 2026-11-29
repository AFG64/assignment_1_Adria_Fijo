# Assignment 2 evidence selection and review

Updated 29 November 2026 against technical main `a2c4db369a0d706fa835dad92f8d896aeceda8c4`. The original captures below describe their actual release dates and SHAs; they are not relabeled as the later records release.

| Report content | Evidence | Current verification |
|---|---|---|
| Before migration | [visit-before.png](evidence/2026-11-26-before-002/visit-before.png) | Captured 26 November at deployed 0d313d7; original checksum passes |
| After migration | [visit-after.png](evidence/2026-11-29-after-002/visit-after.png) | Captured 29 November at deployed ad03e5c; original checksum passes |
| Startup | [startup-migrations.tsv](evidence/2026-11-29-after-002/startup-migrations.tsv) | Dining 002 applied once, then no-op starts |
| Fresh live UI/data | [Technical review](evidence/2026-11-29-technical-review/README.md) | UI and both own-SQL health versions match a2c4db3; original JSON and bill bytes match |
| Actual partial failure | [Browser screenshot](evidence/2026-11-29-technical-review/local-peer-failure.png), [raw HTTP](evidence/2026-11-29-technical-review/local-http.json) | Restaurants stopped locally: own Dining health/history 200, visit POST 503; peer restored, POST 201, synthetic cleanup confirmed |
| Professor access/settings | [Readers](evidence/2026-11-29-technical-review/professor-readers.json) and settings readbacks | Both named professors have resource-group Reader; app scaling and SQL free offer verified |
| CI/CD history | [Every available attempt](evidence/2026-11-29-technical-review/github-attempts.json) | 29 runs / 29 attempts, all successful; failed/fixed evidence remains historically missing |
| Disclosure source | [Course source search](evidence/2026-11-29-technical-review/COURSE_DISCLOSURE.md) | Historical template search; final report uses the student-supplied acknowledgment and AI_USAGE records the detailed contribution |

All 16 before and 15 after checksum entries pass. Original bundles were not modified. Capture SHA differs from evidence commit: before committed as 222d001, after as 87cb20e. After capture describes deployed ad03e5c, not final technical a2c4db3 or a future records release. Migration deployment is [46066675912](https://github.com/AFG64/assignment_1_Adria_Fijo/actions/runs/46066675912); final technical CD is [46298861572](https://github.com/AFG64/assignment_1_Adria_Fijo/actions/runs/46298861572).

## Final records review

The student approved the drafted records and disclosure on 29 November and
authorized publication, passing-CI merge/deployment and submission-tag checks.
Local preparation/checklist drafts were archived outside the published tree;
original migration and technical evidence files are unchanged. Page 5 includes
the actual local stopped-peer capture and the student-supplied AI acknowledgment.

Two historical shortfalls remain disclosed: the ADRs lack three real commit dates,
and the saved audit contains no genuine failed-and-fixed workflow. No dates or
failures were manufactured and no waiver is claimed. See
[submission access](SUBMISSION.md) for stable graded-source/report/live links.
The dated 29-attempt audit does not include later final-publication workflows.
