# Fresh technical verification — 29 November 2026

Source: main `a2c4db369a0d706fa835dad92f8d896aeceda8c4`, with uncommitted documentation changes. No application implementation change was needed. No commit, push, merge, deployment, tag or submission was performed.

## Access diagnosis and supported route

The current session can access the existing Docker Desktop context/socket and authenticated Azure CLI configuration. `docker ps` and `az account show` succeeded without permission changes, credential copying or a new login. Earlier denied accesses were session restrictions, not evidence that the daemon or Azure resources were broken. The first compose command spent time pulling a newer nginx tag; it was interrupted and resumed with `--pull never`, using the available cached image and rebuilding both application images from current source. This is an environment workaround, not a code fix.

Isolated local project: `docker compose --env-file /dev/null -p picky-review up --build --pull never -d --wait --wait-timeout 240`. Empty environment file and new project volumes preserve the normal project's data. Local image VERSION is `local`; source SHA is recorded here rather than relabeling the response. Tests ran with COMPOSE_PROJECT_NAME=picky-review and COMPOSE_ENV_FILES=/dev/null. Original application code did not change.

## Actual partial failure and restoration

Created only synthetic restaurant 21 / saved entry 9 / visit 3. With its detail/form already loaded in the browser, stopped Restaurants using `docker compose --env-file /dev/null -p picky-review stop restaurants`. Dining GET /health and GET /saved-restaurants/9/visits returned 200. Visit POST returned 503 `peer_unavailable`, `retryable=false` in 0.030 seconds. The actual UI Save visit action displayed the error in local-ui-failure.yml and local-peer-failure.png. This is a real stopped-peer test, not a fabricated bug or workflow failure. The browser's expected HTTP-503 console entry is not an unrelated JavaScript exception.

Restoration was in a finally block, with a bounded wait for the screenshot. `compose start restaurants` succeeded; health returned 200; a valid visit POST returned 201 (visit 4). Deleted synthetic saved entry (204), verified empty Dining history, and removed only restaurant 21 with a parameterized local SQL delete. Both own health checks returned 200 afterward. No Azure service was stopped. Containers remain running and healthy; isolated test volumes are retained. local-http.json contains actual HTTP headers, bodies, timings and UTC timestamps; local-outage.txt records restoration. Other integration fixtures belong only to this isolated project.

## Fresh Azure reads

Both /health responses are HTTP 200 with db=ok and full SHA equal to UI release.json. Restaurant, saved-entry and visit-history JSON exactly match the original after bundle; the 648 bill bytes also match. Raw GET responses and request metadata are included. No baseline writes were made. Initial cold UI Dining history read showed its graceful unavailable state, then Retry visit history succeeded and displayed Baseline soup × 2, unit price 3.50, total 7.00. live-restored.png records the loaded page; browser console had zero errors/warnings. Clicking Download bill 1 produced a PDF with the original SHA-256; browser-check.json records the result.

professor-readers.json verifies amartini@faculty.ie.edu and bserra@faculty.ie.edu as Reader at the personal resource group. container-settings.json confirms Single revision, 0–1 replicas, 0.25 CPU/0.5 GiB. sql-settings.json confirms both databases use the free offer with exhaustion AutoPause, min 0.5/max 1 vCore and 60-minute auto-pause; Dining was Resuming at that read. These are readbacks, not configuration changes or a current monetary cost estimate.

## Checks and historical limits

272 unit tests passed; all coverage floors passed. Python lint, JavaScript syntax, system/OpenAPI validation, offline migration checkpoint, Bicep compilation and actionlint passed. All seven local SQL/HTTP checks passed (local-integration.txt). Gitleaks v8.30.1 scanned 53 all-ref commits with zero findings. Original 31 before/after checksum entries still pass. PDF remains five A4 pages; regenerated page 5 was visually checked.

github-attempts.json covers the complete returned inventory (total_count 29) and individually reads every attempt 1..run_attempt. All 29 attempts succeeded; there are no reruns or genuine failed/fixed workflows in available history. Deleted/expired runs cannot be recovered from this API inventory. No run was triggered or failure manufactured. ADR 6–10 still have no prior A2 commit dates; the three-date requirement cannot be repaired by backdating. COURSE_DISCLOSURE.md identifies the exact required template in original assignment_1.md §8; student understanding/review remains pending.
