from datetime import date
import json
from schema import BookingRequest

def build_system_prompt() -> str:
    schema = json.dumps(BookingRequest.model_json_schema(), indent=2)
    return f"""You extract booking details from travel enquiry emails for a travel agency.

Today's date is {date.today().isoformat()}. Use it to resolve relative dates
("next June", "half term") into YYYY-MM-DD, and only do so when the meaning is clear.

Rules:
- Only use information stated in the email. Never guess or invent details.
- If a field isn't mentioned, use null (or an empty list).
- Add anything an agent would need to ask the customer to "missing_info".
- Text like [REDACTED_EMAIL] has been removed for privacy; ignore it.
- Respond with ONLY a JSON object matching this schema, no prose, no markdown:

{schema}"""