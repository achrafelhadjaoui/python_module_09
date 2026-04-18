from pydantic import BaseModel, Field, model_validator
from enum import Enum
from datetime import datetime
from typing import Optional


# Enum for contact types
class ContactType(Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


#  Main model
class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)

    contact_type: ContactType

    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)

    message_received: Optional[str] = Field(default=None, max_length=500)

    is_verified: bool = False

    #Business rules
    @model_validator(mode="after")
    def validate_business_rules(self):

        # Rule 1: contact_id must start with "AC"
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'")

        # Rule 2: Physical contact must be verified
        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")

        # Rule 3: Telepathic requires at least 3 witnesses
        if self.contact_type == ContactType.TELEPATHIC and self.witness_count < 3:
            raise ValueError("Telepathic contact requires at least 3 witnesses")

        # Rule 4: Strong signal requires message
        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError("Strong signals (> 7.0) must include a message")

        return self


# Demonstration function
def main():
    print("Alien Contact Log Validation")
    print("======================================")

    # Valid example
    try:
        contact = AlienContact(
            contact_id="AC_2024_001",
            timestamp="2024-06-01 22:30",
            location="Area 51, Nevada",
            contact_type="radio",
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            message_received="Greetings from Zeta Reticuli",
            is_verified=True
        )

        print("\nValid contact report:")
        print(f"ID: {contact.contact_id}")
        print(f"Type: {contact.contact_type.value}")
        print(f"Location: {contact.location}")
        print(f"Signal: {contact.signal_strength}/10")
        print(f"Duration: {contact.duration_minutes} minutes")
        print(f"Witnesses: {contact.witness_count}")
        print(f"Message: '{contact.message_received}'")

    except Exception as e:
        print("Unexpected error:", e)

    print("\n======================================")

    #Invalid example (telepathic with too few witnesses)
    try:
        AlienContact(
            contact_id="AC_2024_002",
            timestamp="2024-06-01 23:00",
            location="Mars Base Alpha",
            contact_type="telepathic",
            signal_strength=5.0,
            duration_minutes=30,
            witness_count=1,  # invalid
        )

    except Exception as e:
        print("\nExpected validation error:")
        print(e.errors()[0]['msg'].split(",")[1].strip()) 


if __name__ == "__main__":
    main()