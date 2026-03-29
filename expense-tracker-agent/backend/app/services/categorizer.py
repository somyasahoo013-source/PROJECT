from collections import Counter


KEYWORD_MAP = {
    "Food": ["cafe", "coffee", "restaurant", "pizza", "burger", "swiggy", "zomato"],
    "Travel": ["uber", "ola", "flight", "hotel", "metro", "fuel", "train"],
    "Shopping": ["amazon", "myntra", "mall", "store", "flipkart"],
    "Bills": ["electricity", "internet", "rent", "water", "gas", "subscription"],
    "Health": ["pharmacy", "hospital", "clinic", "doctor", "med"],
    "Entertainment": ["netflix", "spotify", "movie", "prime"],
}


def categorize_expense(merchant: str, note: str | None = None, user_feedback: list[str] | None = None) -> tuple[str, float]:
    haystack = f"{merchant} {note or ''}".lower()
    learned_bias = Counter(user_feedback or [])

    best_category = "Miscellaneous"
    best_score = 0
    for category, keywords in KEYWORD_MAP.items():
        score = sum(1 for keyword in keywords if keyword in haystack) + learned_bias.get(category, 0)
        if score > best_score:
            best_category = category
            best_score = score

    confidence = min(0.45 + best_score * 0.15, 0.98)
    return best_category, confidence
