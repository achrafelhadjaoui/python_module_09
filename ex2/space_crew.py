from pydantic import BaseModel, Field, model_validator, ValidationError
from enum import Enum
from datetime import datetime
from typing import List



class Rank(Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)

    rank: Rank

    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)

    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)

    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)

    crew: List[CrewMember] = Field(min_length=1, max_length=12)

    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def validate_mission(self):

        # Rule 1: mission_id must start with "M"
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")

        # Rule 2: must have at least one Commander or Captain
        if not any(
            member.rank in [Rank.COMMANDER, Rank.CAPTAIN]
            for member in self.crew
        ):
            raise ValueError("Mission must have at least one Commander or Captain")

        # Rule 3: long missions need 50% experienced crew
        if self.duration_days > 365:
            experienced = [
                m for m in self.crew if m.years_experience >= 5
            ]
            if len(experienced) < len(self.crew) / 2:
                raise ValueError(
                    "Long missions require at least 50% experienced crew (5+ years)"
                )

        # Rule 4: all crew must be active
        if not all(member.is_active for member in self.crew):
            raise ValueError("All crew members must be active")

        return self



def main():
    print("Space Mission Crew Validation")
    print("=========================================")

    #Valid mission
    try:
        mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date="2025-01-01",
            duration_days=900,
            budget_millions=2500.0,
            crew=[
                {
                    "member_id": "C001",
                    "name": "Sarah Connor",
                    "rank": "commander",
                    "age": 40,
                    "specialization": "Mission Command",
                    "years_experience": 15,
                },
                {
                    "member_id": "C002",
                    "name": "John Smith",
                    "rank": "lieutenant",
                    "age": 35,
                    "specialization": "Navigation",
                    "years_experience": 8,
                },
                {
                    "member_id": "C003",
                    "name": "Alice Johnson",
                    "rank": "officer",
                    "age": 30,
                    "specialization": "Engineering",
                    "years_experience": 6,
                },
            ],
        )

        print("\nValid mission created:")
        print(f"Mission: {mission.mission_name}")
        print(f"ID: {mission.mission_id}")
        print(f"Destination: {mission.destination}")
        print(f"Duration: {mission.duration_days} days")
        print(f"Budget: ${mission.budget_millions}M")
        print(f"Crew size: {len(mission.crew)}")

        print("\nCrew members:")
        for m in mission.crew:
            print(f"- {m.name} ({m.rank.value}) - {m.specialization}")

    except ValidationError as e:
        print("Unexpected error:")
        print(e)

    print("\n=========================================")

    # Invalid mission (no commander/captain)
    try:
        SpaceMission(
            mission_id="M2024_FAIL",
            mission_name="Failed Mission",
            destination="Moon",
            launch_date="2025-01-01",
            duration_days=100,
            budget_millions=500.0,
            crew=[
                {
                    "member_id": "C010",
                    "name": "Bob",
                    "rank": "officer",
                    "age": 30,
                    "specialization": "Engineering",
                    "years_experience": 3,
                }
            ],
        )

    except ValidationError as e:
        print("\nExpected validation error:")
        print(e.errors()[0]['msg'].split(",")[1].strip()) 


if __name__ == "__main__":
    main()