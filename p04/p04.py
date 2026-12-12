
import datetime
from zoneinfo import ZoneInfo

class Journey:

    origin: str
    destination: str

    departure: datetime.datetime
    arrival: datetime.datetime

    duration: datetime.timedelta

    def __init__(self, origin, departure, destination, arrival):
        self.origin = origin
        self.departure = (datetime.datetime
                          .strptime(departure, "%b %d, %Y, %H:%M")
                          .replace(tzinfo=ZoneInfo(origin)))

        self.destination = destination
        self.arrival = (datetime.datetime
                        .strptime(arrival, "%b %d, %Y, %H:%M")
                        .replace(tzinfo=ZoneInfo(destination)))

        self.duration = ( self.arrival.astimezone(datetime.timezone.utc)
                        - self.departure.astimezone(datetime.timezone.utc) )

    def duration_in_minutes(self) -> int:
        return int(self.duration.total_seconds() / 60)

    def __str__(self) -> str:
        return f"{self.origin} @ {self.departure} -> {self.destination} @ {self.arrival} = {self.duration}"

    def __repr__(self) -> str:
        return str(self)

def import_itinerary(itinerary: str) -> list[Journey]:
    journeys = []
    with open(itinerary, "r") as file:
        js = [ j.split("\n") for j in file.read().split("\n\n") ]

        for d, a in js:
            origin, departure    = d[:42].split()[1], d[42:]
            destination, arrival = a[:42].split()[1], a[42:]
            journeys.append(Journey(origin, departure, destination, arrival))

    return journeys

def total_duration(itinerary: list[Journey]) -> int:
    return sum(j.duration_in_minutes() for j in itinerary)

for f in ["test_input.txt", "real_input.txt"]:
    print(f"Total duration for {f}: {total_duration(import_itinerary(f))} minutes")
