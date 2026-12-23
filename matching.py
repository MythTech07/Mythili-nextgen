"""Transparent rule-based MVP logic. This is not a trained machine-learning model."""

CATEGORY_KEYWORDS = {
    "Plastic": ["plastic", "pet", "hdpe", "ldpe", "poly", "bottle"],
    "Paper": ["paper", "cardboard", "carton", "corrugated"],
    "Metal": ["metal", "iron", "steel", "aluminium", "aluminum", "copper"],
    "Textile": ["fabric", "cloth", "textile", "cotton", "garment", "yarn"],
    "Glass": ["glass", "bottle", "jar"],
    "Wood": ["wood", "timber", "sawdust", "plywood"],
}
INDICATIVE_RATES_PER_KG = {
    "Plastic": 18, "Paper": 8, "Metal": 35, "Textile": 12,
    "Glass": 4, "Wood": 6, "Mixed / Other": 3
}

def classify_material(text):
    text = text.lower()
    scores = {category: sum(1 for word in words if word in text)
              for category, words in CATEGORY_KEYWORDS.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] else "Mixed / Other"

def estimate_value(category, quantity):
    # Demonstration-only indicative estimate. Actual prices vary by grade, purity and market.
    return round(INDICATIVE_RATES_PER_KG.get(category, 3) * quantity, 2)

def find_matches(db, category, location):
    rows = db.execute("SELECT * FROM buyers").fetchall()
    results = []
    for buyer in rows:
        score = 0
        if buyer["category"].lower() == category.lower():
            score += 70
        if buyer["location"].strip().lower() == location.strip().lower():
            score += 30
        if score:
            results.append({**dict(buyer), "score": score})
    return sorted(results, key=lambda x: x["score"], reverse=True)
