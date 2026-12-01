# Current handoff

Updated 2026-12-01.

## Operator hold

The user stopped the scanner for Codex quota diagnosis and requested a normal WoW
close on 2026-11-19. The 2026-12-01 reboot brought the enabled host and companion
services back up. The host reports `startup_blocked/multiple_battle_net_windows`,
and no new accepted sweeps have arrived. No game input or screenshots were used in
the quota audit. Private evidence: `~/.local/state/crowley/quota-audit-20261119/`.

## Authorization and scope

The user authorized Crowley refactoring, main/origin/main commits and task-artifact
cleanup. No real trade is authorized. Posting/cancellation/mail/movement still need
an exact immutable batch and a separate current-session arm. Buying, vendors and
crafting automation are outside scope. Steam Deck deployment was cancelled.

## Deployed desktop

- Forever build `1.60.1.70959`, target `forever-us-camwow7`, character Dandune,
  Alliance. The installed host owns launch, AH opening and save/ACK reloads.
- Compatible runtime is the 8b755b9 baseline plus the startup observation-retry
  hotfix. Natural-input/uinput and two-hour listing source changes are **not deployed**.
- Catalog/target revision 11: 509 core + 344 cold IDs, six slices; 566/567 queries
  per sweep, 900-second cadence, 750-second cap. Existing IDs were preserved.
- Server image: `sha256:4d59fd4ed567f45cfa9e8676184d8c8f5cf2eeb2777a60081b1719ce617655f6`.
  Database and mounts were preserved. Source edits alone do not deploy packages.
- Last qualification: sweeps 1011/1012 each queried all 567 items, including all
  176 route dependencies; durations 729/651s, starts 900s apart. These are historical
  results, not evidence of current collection. Read installed state before a cutover.

## Profession expansion

Crafting now supports Tailoring through 250 and Engineering through 300 in
separate dashboard groups alongside Alchemy. The recipe audit and revision 12
catalog are in [WATCHLIST](WATCHLIST.md). The catalog adds 124 cold queries and
five vendor supplies from the verified 70959 export. The market server is deployed with the installed
revision 11 common package. On the last accepted sweep 1080 it returns 61
Tailoring and 41 Engineering positive-margin candidates from historical data.
Revision 12 wheels and the spell audit are under `~/.local/state/crowley/profession-expansion-20261201/`.

The installed WoW product advanced to **1.60.1.71139** after reboot. The finalized DBCache.bin and
latest imported recipe facts are still **70959**. Keep 70959 data tied to its
original build. A live rollout requires a finalized 71139 cache, a normalized
export, a fresh coverage audit and compatible target/server/addon resources.
The revision 12 game-side plan has not been installed.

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
