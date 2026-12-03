import os
import sys
sys.path.insert(0, os.path.dirname(__file__))
from inventory import Inventory


def test_lend_and_back():
    inv = Inventory()
    inv.add("trapano", "Trapano")
    inv.lend("trapano", "Marco", due="2026-12-10")
    assert len(inv.outstanding()) == 1
    assert inv.give_back("trapano", "Marco") is True
    assert inv.outstanding() == []


def test_back_unknown_is_false():
    inv = Inventory()
    assert inv.give_back("inesistente", "Nessuno") is False
