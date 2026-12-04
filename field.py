import math

class FieldPosition:
    """ Represents 2D position (x,y) on the football field"""

    def __init__(self, x: float, y:float):
        self.x = float(x)
        self.y = float(y)

    def distance_to(self, other: "FieldPosition") -> float:
        """ Calculates the Euclidean distance to another field position."""
        return math.sqrt( (self.x - other.x)**2 + (self.y - other.y)**2 )

    def is_within_bounds(self, length: float = 100.0, width: float = 50.0) -> bool:
        """Checks if the position lies within standard CRFC field dimensions (in feet)"""
        return 0.0 <= self.x < length and 0.0 <= self.y < width

    def __repr__(self) -> str:
        return f"FieldPosition(x={self.x}, y={self.y})"

class Bot:
    """A robot on the field: the receiver, a defender, or the QB.

    Attributes:
        bot_id        str               e.g. 'WR1', 'CB1'
        role          str               'receiver', 'defender', or 'qb'
        position      FieldPosition     current (x, y) in feet
        theta         float             heading in radians (0 = +x, downfield)
        velocity      tuple[float,float] (vx, vy) in ft/s
        threat_radius float             ft; only meaningful for defenders
    """

    VALID_ROLES = ('receiver', 'defender', 'qb')

    def __init__(self, bot_id: str, role: str, x: float, y: float,
                 theta: float = 0.0, velocity=(0.0, 0.0), threat_radius: float = 0.0):
        # TODO: raise ValueError if role is not in VALID_ROLES
        # TODO: store every attribute; build self.position = FieldPosition(x, y)
        raise NotImplementedError

    def update_telemetry(self, x: float, y: float, theta: float) -> None:
        """Overwrite position and heading with a new (simulated UDP) reading.

        TODO: replace self.position with FieldPosition(x, y) and set self.theta.
        """
        raise NotImplementedError

    def distance_to(self, other) -> float:
        """Euclidean distance to a FieldPosition OR another Bot.

        TODO: if other is a Bot, use other.position; then reuse
              FieldPosition.distance_to (don't rewrite the math).
        """
        raise NotImplementedError

    def get_threat_level(self, pos: "FieldPosition", max_penalty: float = 10.0) -> float:
        """Threat this bot puts on `pos`, falling off linearly with distance.

            d = distance to pos
            d >= threat_radius   -> 0.0
            otherwise            -> max_penalty * (1 - d / threat_radius)

        So it equals max_penalty on top of the defender and 0 at the edge of its radius.
        TODO: implement. Also return 0.0 if threat_radius <= 0 (avoids divide-by-zero).
        """
        raise NotImplementedError

    def cell(self) -> tuple[int, int]:
        """Grid cell this bot occupies: (int(x), int(y)) with 1 ft cells.

        TODO: implement. Used to seed the multi-source BFS.
        """
        raise NotImplementedError

    def __repr__(self) -> str:
        return f"Bot({self.bot_id!r}, {self.role!r}, {self.position})"
