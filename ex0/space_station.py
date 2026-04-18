from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)

    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)

    last_maintenance: datetime

    is_operational: bool = True

    notes: Optional[str] = Field(default=None, max_length=200)


def main():
    print("Space Station Data Validation")
    print("========================================")

    # Valid station
    try:
        station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance="2024-06-01 12:00",
            is_operational=True,
            notes="Stable and fully operational"
        )

        print("\nValid station created:")
        print(f"ID: {station.station_id}")
        print(f"Name: {station.name}")
        print(f"Crew: {station.crew_size} people")
        print(f"Power: {station.power_level}%")
        print(f"Oxygen: {station.oxygen_level}%")
        print(f"Status: {'Operational' if station.is_operational else 'Non-operational'}")

    except Exception as e:
        print("Unexpected error:", e)

    print("\n========================================")

    # Invalid station (crew_size > 20)
    try:
        SpaceStation(
            station_id="ISS999",
            name="Broken Station",
            crew_size=50,  #  invalid
            power_level=50.0,
            oxygen_level=70.0,
            last_maintenance="2024-06-01 12:00",
            is_operational=False
        )

    except Exception as e:
        print("\nExpected validation error:")
        print(e.errors()[0]['msg'])  # Print the first error message


if __name__ == "__main__":
    main()