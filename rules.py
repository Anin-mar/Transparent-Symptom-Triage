"""Transparent, rule-based symptom-triage prototype for an AI in medicine competition.

The example triggers and thresholds are not clinically validated.
"""

# Rules are checked in order; the first match wins. `keywords` means any listed
# phrase can trigger a rule. `keyword_groups` requires at least one phrase from
# each group. Temperature conditions are evaluated with the text conditions.
RULES = [
    {
        "id": "urgent_chest_pain",
        "level": "urgent",
        "description": "Chest pressure or pain wording matched an example red-flag phrase.",
        "keywords": [
            "chest pain", "pressure in my chest", "tightness in chest",
            "chest tightness", "crushing chest pain", "chest pressure",
        ],
        "temperature_min_c": None,
    },
    {
        "id": "urgent_breathing_difficulty",
        "level": "urgent",
        "description": "A breathing-difficulty phrase matched an example red-flag phrase.",
        "keywords": [
            "difficulty breathing", "shortness of breath", "can't breathe",
            "cannot breathe", "hard to breathe", "gasping", "trouble breathing",
        ],
        "temperature_min_c": None,
    },
    {
        "id": "urgent_neurological_signs",
        "level": "urgent",
        "description": "A sudden neurological warning phrase matched an example rule.",
        "keywords": [
            "slurred speech", "facial droop", "one-sided weakness",
            "face drooping", "sudden weakness on one side", "sudden one-sided weakness",
            "sudden severe headache", "confusion", "suddenly confused",
        ],
        "temperature_min_c": None,
    },
    {
        "id": "urgent_severe_bleeding_or_fainting",
        "level": "urgent",
        "description": "A severe bleeding or loss-of-consciousness phrase matched an example rule.",
        "keywords": [
            "vomiting blood", "coughing up blood", "uncontrolled bleeding",
            "fainting", "passed out", "heavy bleeding", "bleeding won't stop",
        ],
        "temperature_min_c": None,
    },
    {
        "id": "urgent_allergic_reaction",
        "level": "urgent",
        "description": "A severe swelling or breathing-related allergy phrase matched an example rule.",
        "keywords": [
            "throat swelling", "tongue swelling", "hives with trouble breathing",
            "swollen tongue", "swollen throat",
        ],
        "temperature_min_c": None,
    },
    {
        "id": "urgent_abdominal_or_infection_signs",
        "level": "urgent",
        "description": "A severe abdominal or infection warning phrase matched an example rule.",
        "keywords": [
            "rigid abdomen", "severe right lower abdominal pain",
            "high fever with chills and confusion",
        ],
        "temperature_min_c": None,
    },
    {
        "id": "urgent_fever_with_stiff_neck_or_rash",
        "level": "urgent",
        "description": "Example combination matched: temperature at least 38.5 C plus stiff neck or rash.",
        "keyword_groups": [["stiff neck", "rash"]],
        "temperature_min_c": 38.5,
    },
    {
        "id": "urgent_high_temperature",
        "level": "urgent",
        "description": "Temperature is at or above the illustrative threshold of 40.0 C.",
        "keywords": [],
        "temperature_min_c": 40.0,
    },
    {
        "id": "routine_example",
        "level": "routine",
        "description": "No urgent example rule matched.",
        "keywords": [],
        "temperature_min_c": None,
    },
]


def _has_phrase(text, phrase):
    """Find a phrase unless a nearby negation clearly says it is absent."""
    negations = {"no", "not", "never", "without", "denies", "denied"}
    start = 0
    while True:
        index = text.find(phrase, start)
        if index < 0:
            return False
        preceding_words = text[:index].split()[-4:]
        if not negations.intersection(preceding_words):
            return True
        start = index + len(phrase)


def _matches(rule, symptom_text, temperature_c):
    """Return whether a rules phrase groups and temperature conditions match."""
    keyword_groups = rule.get("keyword_groups")
    if keyword_groups is None:
        keyword_groups = [rule.get("keywords", [])]
    keyword_match = all(
        not group or any(_has_phrase(symptom_text, phrase) for phrase in group)
        for group in keyword_groups
    )
    threshold = rule.get("temperature_min_c")
    temperature_match = threshold is None or (
        temperature_c is not None and temperature_c >= threshold
    )
    # Standalone temperature rules need no matching phrase; combination rules
    # with keyword groups require both the phrase condition and temperature.
    if threshold is not None and not any(keyword_groups):
        return temperature_match
    return keyword_match and temperature_match


def assess(text, temperature_c=None):
    """Return the first matching example rule, its triage label, and reason."""
    symptom_text = text.casefold()
    for rule in RULES:
        if _matches(rule, symptom_text, temperature_c):
            return {
                "level": rule["level"],
                "rule_id": rule["id"],
                "reason": rule["description"],
            }
    # The catch-all rule normally matches; keep a safe fallback for edited rules.
    return {
        "level": "routine",
        "rule_id": "routine_example",
        "reason": "No urgent example rule matched.",
    }
