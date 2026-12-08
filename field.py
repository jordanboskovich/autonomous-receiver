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
        self.bot_id = bot_id
        if role not in self.VALID_ROLES:
            raise ValueError 
        else: 
            self.role = role
        self.position = FieldPosition(x, y)
        self.theta = theta
        self.velocity = velocity
        self.threat_radius = threat_radius

    def update_telemetry(self, x: float, y: float, theta: float) -> None:
        """Overwrite position and heading with a new (simulated UDP) reading."""
        self.position = FieldPosition(x, y)
        self.theta = theta

    def distance_to(self, other) -> float:
        """Euclidean distance to a FieldPosition OR another Bot."""
        if type(other) == Bot:
            return self.position.distance_to(other.position)
        elif type(other) == FieldPosition:
            return self.position.distance_to(other)
        else:
            raise ValueError

    def get_threat_level(self, pos: "FieldPosition", max_penalty: float = 10.0) -> float:
        """Threat this bot puts on `pos`, falling off linearly with distance.

            d = distance to pos
            d >= threat_radius   -> 0.0
            otherwise            -> max_penalty * (1 - d / threat_radius)

        So it equals max_penalty on top of the defender and 0 at the edge of its radius."""
        d = self.distance_to(pos)

        if self.threat_radius <= 0 or d >= self.threat_radius:
            return 0.0
        else:
            return max_penalty * (1 - d/self.threat_radius)

    def cell(self) -> tuple[int, int]:
        """Grid cell this bot occupies: (int(x), int(y)) with 1 ft cells."""
        return (int(self.position.x), int(self.position.y))

    def __repr__(self) -> str:
        return f"Bot({self.bot_id!r}, {self.role!r}, {self.position})"
