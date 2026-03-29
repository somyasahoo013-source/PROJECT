from datetime import date
from io import BytesIO
import re

import pdfplumber
import pytesseract
from PIL import Image

from app.services.categorizer import categorize_expense


def extract_text_from_upload(filename: str, content: bytes) -> str:
    if filename.lower().endswith(".pdf"):
        with pdfplumber.open(BytesIO(content)) as pdf:
            return "\n".join(page.extract_text() or "" for page in pdf.pages)

    image = Image.open(BytesIO(content))
    return pytesseract.image_to_string(image)


def parse_receipt_text(raw_text: str) -> dict:
    lines = [line.strip() for line in raw_text.splitlines() if line.strip()]
    merchant = lines[0][:120] if lines else "Unknown Merchant"

    amount_match = re.search(r"(\d+[.,]\d{2})", raw_text.replace(",", ""))
    amount = float(amount_match.group(1)) if amount_match else 0.0

    date_match = re.search(r"(20\d{2})[-/](\d{1,2})[-/](\d{1,2})", raw_text)
    if date_match:
        expense_date = date(int(date_match.group(1)), int(date_match.group(2)), int(date_match.group(3)))
    else:
        expense_date = date.today()

    category, confidence = categorize_expense(merchant, raw_text)
    return {
        "merchant": merchant,
        "amount": amount,
        "expense_date": expense_date,
        "category_name": category,
        "confidence": confidence,
        "raw_text": raw_text,
    }
