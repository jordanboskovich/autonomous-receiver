"""
scenario_loader.py - read scenario files (stand-ins for wireless UDP telemetry).

JSON format (see scenarios/slant.json):
    {
      "name": "slant",
      "description": "...",
      "field":     {"length": 100, "width": 50},
      "receiver":  {"id": "WR1", "x": 10, "y": 8, "theta": 0.0},
      "target":    {"x": 24, "y": 22},
      "defenders": [{"id": "CB1", "x": 14, "y": 9, "theta": 3.14, "threat_radius": 6}, ...]
    }

CSV format (defenders only, see scenarios/cover2_defenders.csv):
    id,role,x,y,theta,threat_radius
"""

import csv
import json

from field import Bot, FieldPosition


class Scenario:
    def __init__(self, name, description, length, width, receiver, target, defenders):
        self.name = name                # str
        self.description = description  # str
        self.length = length            # int, field length in ft (grid width)
        self.width = width              # int, field width in ft (grid height)
        self.receiver = receiver        # Bot with role 'receiver'
        self.target = target            # (x, y) target catch cell
        self.defenders = defenders      # list[Bot] with role 'defender'

    def defender_cells(self):
        """The multi-source BFS seeds: one (x, y) grid cell per defender."""
        # Bot.cell() turns the float position (e.g. 14.0, 9.0) into an int cell (14, 9),
        # which is what the grid graph and the threat dict use as keys.
        return [d.cell() for d in self.defenders]


def _check_in_bounds(label, x, y, length, width):
    """Raise ValueError if (x, y) is off the field.

    Checking here means a bad scenario file fails immediately with a clear
    message, instead of crashing somewhere deep inside A*.
    """
    if not FieldPosition(x, y).is_within_bounds(length, width):
        raise ValueError(f"{label} at ({x}, {y}) is outside the {length}x{width} field")


def load_scenario(path: str) -> Scenario:
    """Load a JSON scenario file into a Scenario."""
    # json.load turns the file into nested Python dicts and lists.
    with open(path) as f:
        data = json.load(f)

    # Field size. Default to the CRFC field if the file leaves it out.
    field = data.get("field", {})
    length = int(field.get("length", 100))
    width = int(field.get("width", 50))

    # Receiver: the robot we are planning for.
    r = data["receiver"]
    _check_in_bounds("receiver", r["x"], r["y"], length, width)
    receiver = Bot(r["id"], "receiver", r["x"], r["y"], theta=r.get("theta", 0.0))

    # Target catch cell. int() so it matches grid cells exactly; A* compares
    # (x, y) == goal, and 24.0 vs 24 would be fine in Python but ints keep it clean.
    t = data["target"]
    _check_in_bounds("target", t["x"], t["y"], length, width)
    target = (int(t["x"]), int(t["y"]))

    # Defenders: one Bot each, with its own threat radius.
    defenders = []
    for d in data["defenders"]:
        _check_in_bounds(f"defender {d['id']}", d["x"], d["y"], length, width)
        defenders.append(Bot(d["id"], "defender", d["x"], d["y"],
                             theta=d.get("theta", 0.0),
                             threat_radius=d.get("threat_radius", 6)))

    return Scenario(
        name=data.get("name", path),
        description=data.get("description", ""),
        length=length,
        width=width,
        receiver=receiver,
        target=target,
        defenders=defenders,
    )


def load_defenders_csv(path: str) -> list:
    """Load defenders from a CSV with header id,role,x,y,theta,threat_radius."""
    defenders = []
    with open(path, newline="") as f:
        # DictReader uses the header row as keys, so each row is a dict like
        # {'id': 'CB1', 'role': 'defender', 'x': '14', ...}. Every value is a
        # STRING, which is why the numbers need float().
        for row in csv.DictReader(f):
            defenders.append(Bot(row["id"], row["role"],
                                 float(row["x"]), float(row["y"]),
                                 theta=float(row["theta"]),
                                 threat_radius=float(row["threat_radius"])))
    return defenders
