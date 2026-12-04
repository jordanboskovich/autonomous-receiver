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

from field import Bot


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
        """[d.cell() for d in self.defenders]: the multi-source BFS seeds."""
        # TODO
        raise NotImplementedError


def load_scenario(path: str) -> Scenario:
    """Load a JSON scenario file into a Scenario.

    TODO:
    - json.load the file
    - receiver -> Bot(id, 'receiver', x, y, theta)
    - each defender -> Bot(id, 'defender', x, y, theta, threat_radius=...)
    - target -> (int(x), int(y))
    - raise ValueError if the receiver, target, or any defender is out of
      bounds (FieldPosition.is_within_bounds), so bad files fail loudly
      instead of crashing deep inside A*
    """
    raise NotImplementedError


def load_defenders_csv(path: str) -> list:
    """Load defenders from a CSV with header id,role,x,y,theta,threat_radius.

    TODO: use csv.DictReader; convert numeric fields with float(); return list[Bot].
    """
    raise NotImplementedError
