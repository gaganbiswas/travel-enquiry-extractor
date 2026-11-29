from openai import OpenAI, OpenAIError
import os
from dotenv import load_dotenv
from utils import strip_confidential_info
from prompt import build_system_prompt
from schema import BookingRequest
from pydantic import ValidationError
import sys

load_dotenv()

MODEL = os.getenv("MODEL", "inclusionai/ling-3.0-flash")
MAX_RETRIES = 2


def main():
    client = OpenAI(  
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv('OPENROUTER_API_KEY')
    )

    with open("email.txt") as f:
        text, confidential_details = strip_confidential_info(f.read()).values()
        messages = [
                {"role": "system", "content": build_system_prompt()},
                {"role": "user", "content": text},
        ]

        for attempt in range(MAX_RETRIES):
            try:
                response = client.chat.completions.create(
                    model="inclusionai/ling-3.0-flash",
                    messages=messages,
                    temperature=0
                )

                raw = response.choices[0].message.content or ""
                cleaned = raw.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()

                try:
                    booking_details=BookingRequest.model_validate_json(cleaned)
                except ValidationError as err:
                    if attempt == MAX_RETRIES:
                        sys.exit(f"Model didn't return valid booking JSON after {MAX_RETRIES} attempts:\n{err}")
                    messages += [
                        {"role": "assistant", "content": raw},
                        {"role": "user", "content": f"That JSON was invalid:\n{err}\nReturn corrected JSON only."},
                    ]
            except OpenAIError as err:
                sys.exit(f"API error: {err}")

        print(booking_details.model_dump_json(indent=2))
        print("#### CONFIDENTIAL DETAILS ####")
        print(confidential_details)


if __name__ == "__main__":
    main()