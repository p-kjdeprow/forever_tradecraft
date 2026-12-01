# Current handoff

Updated 2026-12-01.

## Scanner recovery

The user authorized resuming scans. After reboot, Battle.net had multiple windows
and WoW had updated to 71139. A normal in-game exit finalized the 71139 cache.
The matching recipe export, coverage audit, and deployment receipts are in
`~/.local/state/crowley/scan-recovery-71139/`. Compare the house's latest accepted
sweep with the installed plan before reporting fresh collection.

## Authorization and scope

The user authorized Crowley refactoring, main/origin/main commits and task-artifact
cleanup. No real trade is authorized. Posting/cancellation/mail/movement still need
an exact immutable batch and a separate current-session arm. Buying, vendors and
crafting automation are outside scope. Steam Deck deployment was cancelled.

## Deployed desktop

- Forever build `1.60.1.71139`, target `forever-us-camwow7`, character Dandune,
  Alliance. The installed host owns launch, AH opening and save/ACK reloads.
  On 71139, `GetRealmName()` returned an empty string in-world. The client
  reports Hillmont from `UnitFullName("player")`, which both add-ons use for
  native identity. The selected auction house key remains `us-normal-alliance`.
- Compatible runtime is the 8b755b9 baseline plus the startup observation-retry
  hotfix. Natural-input/uinput and two-hour listing source changes are **not deployed**.
- Catalog/target revision 13: 509 core + 468 cold IDs, six slices; 587 queries
  per sweep, 900-second cadence, 750-second cap. Existing IDs were preserved.
- Server image: `sha256:1af82578eb1391d7a11299fd04897ed7642fbe4c2ede63cb6ae39fe525d32a0d`.
  Database and mounts were preserved. Source edits alone do not deploy packages.
- Last qualification: sweeps 1011/1012 each queried all 567 items, including all
  176 route dependencies; durations 729/651s, starts 900s apart. These are historical
  results, not evidence of current collection. Read installed state before a cutover.

## Profession expansion

Crafting supports Tailoring through 250 and Engineering through 300 in separate
dashboard groups alongside Alchemy. The [WATCHLIST](WATCHLIST.md) records the
initial profession audit on 70959. The 71139 export imported 2,283 recipes and
4,599 item facts. Revision 13 retains the 124 new cold queries and five vendor
supplies after rerunning the coverage audit. Recipe facts and sweep prices remain
keyed by build. The Merchant's Favor catalog covers the verified recipe identities
on both builds.

## Retained functionality

- Main dashboard: Alchemy/Tailoring/Engineering, up to 25 results per profession, saved skill
  and profit filters; positive margins are displayed without an activity gate.
- Recipe watch remains. User-managed alert work was paused; do not resume it here.
- Merchant's Favor tab: all 28 recipes, positive-margin priority, finite shared-stock
  optimization, daily-writ completion and ownership controls. User progress defaults
  Neutral 2,150, Favor 30, character level 35. No gold or Alchemy-skill cap. See
  [Merchant's Favor](MERCHANT_FAVOR.md).
- Scanner, market and automation are separate packages/addons, composed by host.
  Seller source matches price, uses per-item batches and recycles only managed
  listings. No current-build movement route or live trading session is qualified.

## Efficient operation

The compatible host install now adds only ops CLI, `watch.py` and `usage.py`;
the remaining files in the 27-file package stay on the installed baseline. `doctor`
passes and the stopped-services watch returns exit 3 without restarting anything.
The user requested reversal of Codex session changes. The added project config
and general session/review restrictions have been removed. Improvements are
limited to Crowley operations; existing user Codex settings remain in control.

See [local Crowley operations](LOCAL_OPERATIONS.md). `uv run crowley-ops usage`
reports local token increments; `uv run crowley-ops watch --after-sweep ID --count 2`
is a local read-only wait that reports evidence changes and writes a final receipt.

## Read only when relevant

[Scan operation](REPEATING_SCANS.md) · [Architecture](ARCHITECTURE.md) ·
[Testing](TESTING.md) · [Seller](SELLER.md) · [Input qualification](HUMAN_INPUT.md) ·
[Listing defaults](LISTING_DEFAULTS.md) · [Recovery](SCANNER_RECOVERY_20261118.md).
The complete previous handoff, receipts and decisions are preserved in
[the dated history](history/HANDOFF_20261119.md). Historical state is not current authority.
