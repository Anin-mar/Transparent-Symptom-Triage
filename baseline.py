"""A tiny keyword/threshold baseline for comparison with the example rules."""

URGENT_KEYWORDS = ["chest pain", "difficulty breathing", "shortness of breath"]
URGENT_TEMPERATURE_C = 40.0


def assess(text, temperature_c=None):
    """Classify with simple baseline checks and return level plus trigger."""
    symptom_text = text.casefold()
    for keyword in URGENT_KEYWORDS:
        if keyword in symptom_text:
            return {"level": "urgent", "trigger": f"keyword:{keyword}"}
    if temperature_c is not None and temperature_c >= URGENT_TEMPERATURE_C:
        return {"level": "urgent", "trigger": f"temperature>={URGENT_TEMPERATURE_C}"}
    return {"level": "routine", "trigger": "no_baseline_match"}
