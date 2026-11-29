import re

def strip_confidential_info(text: str):
    email_re = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'
    card_re = r'\b(?:\d[ -]?){13,19}\b'
    phone_re = r'(?<!\w)(?:\+?\d[\d\s().-]{7,}\d)(?!\w)'

    card_details = re.findall(card_re, text)
    cleaned_text = re.sub(card_re, '[REDACTED_CARD]', text)

    emails = re.findall(email_re, cleaned_text)
    cleaned_text = re.sub(email_re, '[REDACTED_EMAIL]', cleaned_text)

    phone_numbers = re.findall(phone_re, cleaned_text)
    cleaned_text = re.sub(phone_re, '[REDACTED_PHONE]', cleaned_text)

    return {
        "text": cleaned_text.strip(),
        "confidential_details": {
            "card_details": card_details,
            "emails": emails,
            "phone_numbers": phone_numbers
        }
    }