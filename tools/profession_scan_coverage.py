"""Audit Tailoring and Engineering recipes and add their missing market observations.

Read the build-pinned export using CROWLEY_DATABASE_URL. With no --write this
prints an audit and leaves the catalog untouched. This tool never deploys.
"""

from __future__ import annotations

import argparse
import json
import os
from collections import Counter, defaultdict
from dataclasses import replace
from pathlib import Path

import psycopg
from crowley_common.watchlist import Catalog
from crowley_market.analysis.trading_summary import PROFESSION_PROFILE, _eligibility
from crowley_market.client_data import item_names, load_client_data

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "packages/common/src/crowley_common/data/first_run.json"
PROFESSIONS = ("tailoring", "engineering")
VENDORS = {
    3030: "https://www.wowhead.com/forever/item=3030/razor-arrow",
    4399: "https://www.wowhead.com/forever/npc=242498/reagent-bot",
    4400: "https://www.wowhead.com/forever/item=4400/heavy-stock",
    10647: "https://www.wowhead.com/forever/npc=242498/reagent-bot",
    10648: "https://www.wowhead.com/forever/item=10648/blank-parchment",
}

# The crafted arrows and their bind-on-pickup schematics have distinct item IDs.
BINDING_CORRECTIONS = {
    274387: "https://www.wowhead.com/forever/item=274387/swiftfeather-arrow",
}
CATEGORIES = {
    0: "consumables",
    1: "containers",
    2: "equipment",
    4: "equipment",
    6: "consumables",
    7: "components",
}


def audit(conn: psycopg.Connection, catalog: dict) -> tuple[dict, list[dict]]:
    build = catalog["client_build"]
    facts, recipes = load_client_data(conn, build, extra_vendor_supply_ids=frozenset(VENDORS))
    item_professions: dict[int, set[str]] = defaultdict(set)
    item_roles: dict[int, set[str]] = defaultdict(set)
    audit_rows = []
    items = {item["item_id"]: item for item in catalog["items"]}
    blocked_ids = {i for i, row in items.items() if row["auction_eligibility"] == "not_tradeable"}
    blocked_ids -= BINDING_CORRECTIONS.keys()
    for profession in PROFESSIONS:
        for recipe in recipes:
            if profession not in recipe.professions:
                continue
            eligible = _eligibility(replace(recipe, professions=frozenset({profession})))
            requirements = (*recipe.outputs, *recipe.reagents)
            if eligible is None:
                status = "above_cap_or_no_skill_evidence"
            elif any(item_id in blocked_ids and item_id not in VENDORS for item_id, _ in requirements):
                status = "catalog_non_tradeable"
            elif len(recipe.outputs) != 1:
                status = "unsupported_output"
            elif any(item_id not in facts for item_id, _ in requirements):
                status = "missing_item_facts"
            elif facts[recipe.outputs[0][0]].bonding not in (0, 2, 3):
                status = "bound_output"
            elif any(
                facts[i].bonding not in (0, 2, 3) and facts[i].vendor_bundle_size is None
                for i, _ in recipe.reagents
            ):
                status = "bound_input"
            else:
                status = "market_candidate"
                for role, pairs in (("output", recipe.outputs), ("input", recipe.reagents)):
                    for item_id, _ in pairs:
                        item_professions[item_id].add(profession)
                        item_roles[item_id].add(role)
            audit_rows.append(
                {
                    "profession": profession,
                    "spell_id": recipe.spell_id,
                    "status": status,
                    "eligibility_skill": eligible.skill_level if eligible else None,
                    "required_skill": eligible.required_skill if eligible else None,
                    "outputs": recipe.outputs,
                    "reagents": recipe.reagents,
                    "teaching_items": recipe.acquisition.teaching_item_ids,
                }
            )

    ids = sorted(item_professions)
    names = item_names(conn, build, ids)
    classes = dict(
        conn.execute(
            """SELECT i.item_id, i.class_id FROM client_items AS i
           JOIN latest_client_export AS e ON e.id = i.export_id
           WHERE e.client_build=%s AND i.item_id=ANY(%s)""",
            (build, ids),
        ).fetchall()
    )
    changes: Counter = Counter()
    coverage = {}
    for item_id in ids:
        item = items.get(item_id)
        vendor = facts[item_id].vendor_bundle_size is not None and item_roles[item_id] == {"input"}
        if item is not None and item["status"] == "active":
            coverage[item_id] = item["pool"]
            continue
        if (
            vendor
            and item is not None
            and item["status"] == "excluded"
            and item["reason"].startswith("The reference route explicitly buys this supply from a vendor")
        ):
            coverage[item_id] = "vendor"
            continue
        if (
            item is not None
            and item["auction_eligibility"] == "not_tradeable"
            and item_id in blocked_ids
            and not vendor
        ):
            raise ValueError(f"nontradeable catalog dependency {item_id} unexpectedly passed eligibility")
        if vendor:
            status = "excluded"
            reason = (
                "The reference route explicitly buys this supply from a vendor; "
                "use build-pinned bundle facts."
            )
        else:
            status = "active"
            reason = (
                "Market dependency for Tailoring through 250 or Engineering through 300; "
                "sample in the cold rotation."
            )
        changes["vendor" if vendor else "activated" if item else "added"] += 1
        coverage[item_id] = "vendor" if vendor else "cold"
        source = (
            VENDORS[item_id]
            if vendor
            else BINDING_CORRECTIONS.get(item_id, f"https://www.wowhead.com/forever/item={item_id}")
        )
        items[item_id] = {
            **(item or {}),
            "item_id": item_id,
            "name": names[item_id],
            "category": (item or {}).get("category", CATEGORIES.get(classes[item_id], "trade_goods")),
            "tags": sorted(set((item or {}).get("tags", ())) | {"profession-strategy"}),
            "professions": sorted(set((item or {}).get("professions", ())) | item_professions[item_id]),
            "roles": sorted(set((item or {}).get("roles", ())) | item_roles[item_id]),
            "status": status,
            "pool": "cold",
            "reason": reason,
            "evidence": "client_data",
            "auction_eligibility": "unverified",
            "binding": "bind_on_equip" if facts[item_id].bonding == 2 else "none_in_tooltip",
            "source_urls": sorted(set((item or {}).get("source_urls", ())) | {source}),
        }
    catalog["items"] = [items[i] for i in sorted(items)]
    report = {
        "client_build": build,
        "changes": dict(changes),
        "caps": {p: PROFESSION_PROFILE[p][1] for p in PROFESSIONS},
        "recipes": {
            p: dict(Counter(r["status"] for r in audit_rows if r["profession"] == p)) for p in PROFESSIONS
        },
        "coverage": dict(Counter(coverage.values())),
    }
    return report, audit_rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=CATALOG)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--audit", type=Path, help="optional spell-by-spell JSON report")
    args = parser.parse_args()
    catalog = json.loads(args.catalog.read_text())
    with psycopg.connect(os.environ["CROWLEY_DATABASE_URL"]) as conn, conn.transaction():
        conn.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ READ ONLY")
        report, rows = audit(conn, catalog)
    Catalog.model_validate_json(json.dumps(catalog))
    if args.write:
        args.catalog.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n")
    if args.audit:
        args.audit.write_text(json.dumps({**report, "spell_rows": rows}, indent=2) + "\n")
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
