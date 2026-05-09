from dataclasses import dataclass


@dataclass
class MovieStatsDTO:
    total: int
    watched: int
    watching: int
    planned: int
    average_rating: float