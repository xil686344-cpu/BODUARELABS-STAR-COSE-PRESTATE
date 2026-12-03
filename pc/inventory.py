"""Items with qty/expiry/owner/box plus loans. Offline, no network."""
from datetime import date


def _parse_day(value):
    y, m, d = (int(x) for x in value.split("-"))
    return date(y, m, d)


class Inventory:
    def __init__(self):
        self.items = {}
        self.loans = []

    def add(self, item_id, name, qty="", expiry=None, owner="", box=""):
        self.items[item_id] = {"id": item_id, "name": name, "qty": qty,
                               "expiry": expiry, "owner": owner, "box": box}
        return self.items[item_id]

    def consume(self, item_id):
        return self.items.pop(item_id, None) is not None

    def move_box(self, item_id, box):
        self.items[item_id]["box"] = box
        return self.items[item_id]

    def days_left(self, item_id, today=None):
        exp = self.items[item_id].get("expiry")
        if not exp:
            return None
        today = today or date.today().isoformat()
        return (_parse_day(exp) - _parse_day(today)).days

    def expiring_within(self, days, today=None):
        out = []
        for item_id in self.items:
            left = self.days_left(item_id, today)
            if left is not None and left <= days:
                out.append((left, self.items[item_id]))
        return [item for _, item in sorted(out)]

    def lend(self, item_id, to, due=None):
        loan = {"item": item_id, "to": to, "due": due, "returned": False}
        self.loans.append(loan)
        return loan

    def give_back(self, item_id, to):
        for loan in self.loans:
            if loan["item"] == item_id and loan["to"] == to and not loan["returned"]:
                loan["returned"] = True
                return True
        return False

    def outstanding(self):
        return [loan for loan in self.loans if not loan["returned"]]

    def to_json(self):
        return {"items": self.items, "loans": self.loans}

    @classmethod
    def from_json(cls, payload):
        obj = cls()
        obj.items = dict(payload.get("items", {}))
        obj.loans = list(payload.get("loans", []))
        return obj
