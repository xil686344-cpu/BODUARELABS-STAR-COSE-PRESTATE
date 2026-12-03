"""Lent/borrowed ledger with due dates. Offline CLI."""
import argparse
import json
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from store import Store
from inventory import Inventory

DB = os.path.join(os.path.dirname(__file__), "..", "prestiti.json")
SEED = os.path.join(os.path.dirname(__file__), "..", "app", "data.json")


def load_inv():
    store = Store(DB)
    raw = store.load(None)
    if raw:
        return Inventory.from_json(raw), store
    inv = Inventory()
    with open(SEED, encoding="utf-8") as f:
        seed = json.load(f)
    for it in seed.get("seed_items", []):
        inv.add(it["id"], it["name"], it.get("qty", ""), None,
                it.get("owner", ""), it.get("box", ""))
    return inv, store


def save_inv(inv, store):
    store.data = inv.to_json()
    store.save()


def main(argv=None):
    ap = argparse.ArgumentParser(prog="prestiti")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_lend = sub.add_parser("lend")
    p_lend.add_argument("id")
    p_lend.add_argument("to")
    p_lend.add_argument("--due", default=None)
    p_back = sub.add_parser("back")
    p_back.add_argument("id")
    p_back.add_argument("to")
    sub.add_parser("outstanding")
    args = ap.parse_args(argv)
    inv, store = load_inv()
    if args.cmd == "lend":
        if args.id not in inv.items:
            inv.add(args.id, args.id)
        inv.lend(args.id, args.to, args.due)
        save_inv(inv, store)
        print(f"prestato {args.id} a {args.to}")
    elif args.cmd == "back":
        ok = inv.give_back(args.id, args.to)
        save_inv(inv, store)
        print("restituito" if ok else "nessun prestito trovato")
    elif args.cmd == "outstanding":
        for loan in inv.outstanding():
            print(f"{loan['item']} → {loan['to']}\trestituzione: {loan['due'] or '-'}")


if __name__ == "__main__":
    main()
