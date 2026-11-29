# Populated Azure baseline after migration 002

Captured from the live system on 29 November 2026; exact UTC capture times are
recorded in [capture.json](capture.json) and HTTP dates in
[response-metadata.json](response-metadata.json).
Deployed source: `ad03e5c610c60b6eba966a66f8c9bcfd649f2717`.

## Before/after comparison

The [before bundle](../2026-11-26-before-002/README.md) records the same baseline
on 001. Read-only GET comparisons confirmed that all original restaurant,
saved-entry, visit, item and bill fields remain identical. Restaurant 15, saved
entry 1, visit 1, item 1 and bill 1 are unchanged. The added response field is
`line_total: 7.0`: quantity 2 × unit price 3.50. The original 001 migration file
checksums also remain unchanged; capture.json includes the new 002 checksum.

- [Restaurant and visit page](restaurant-after.png) and [visit detail](visit-after.png)
  show `Baseline soup × 2 · Unit price 3.50 · Total 7.00`.
- [Original bill downloaded after the upgrade](baseline-bill.pdf) and
  [rendered preview](bill-preview.png) were visually checked. The browser download
  equals the API download and before PDF byte for byte: 648 bytes, SHA-256
  `abc73e5230c4d7659f95e0f4871c4e1aa3d77f16d49d2c2bea3c469e46ead63e`.
- [Restaurant](restaurant.json), [saved entry](saved-entry.json) and
  [visit history](visit-history.json) retain the complete captured responses.

## Release and startup

[Deployment metadata](deployment.json) records the successful
[main pipeline](https://github.com/AFG64/assignment_1_Adria_Fijo/actions/runs/46066675912)
following [PR #13](https://github.com/AFG64/assignment_1_Adria_Fijo/pull/13).
[UI release](release.json) and [both API health responses](health.json) independently
match the full deployed SHA above. These are observations of this release; later
releases have their own SHAs.

[Actual Azure startup logs](startup-migrations.tsv), also retained as the
[raw query response](startup-migrations.json), show Dining applying and committing
002 at `2026-11-27T20:57:42.883Z`. Restaurants applied zero changes, and subsequent
startups applied zero migrations. The query is restricted to migration messages
from these two apps after the PR #13 merge.

Initial browser/API requests encountered timeouts/503 while the idle services
and serverless SQL resumed. Bounded read-only retries subsequently confirmed
both own-database health checks, and the successful page was captured afterwards.
No baseline data was created, updated or deleted during this capture.

The user delegated this capture and verification before the subsequent recovery
release. This bundle was saved and checked before that release. SHA256SUMS
records integrity of every other file in this directory.
