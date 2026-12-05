"""Command-line demo for the editable example triage rules."""

import rules


def main():
    """Ask for symptom text and an optional temperature, then show the match."""
    print("Educational triage rules demo")
    symptoms = input("Describe symptoms (demo only): ")
    raw_temperature = input("Temperature in C, or press Enter to skip: ").strip()
    try:
        temperature = float(raw_temperature) if raw_temperature else None
    except ValueError:
        print("Please enter a number for temperature, or leave it blank.")
        return

    result = rules.assess(symptoms, temperature)
    print(f"Triage level: {result['level']}")
    print(f"Rule triggered: {result['rule_id']}")
    print(f"Why: {result['reason']}")
    print("\nDisclaimer: This is a toy programming example, not medical advice or a validated triage tool.")
    print("It may miss serious problems or flag harmless ones. If someone may be in immediate danger, tell a trusted adult and contact local emergency services.")


if __name__ == "__main__":
    main()
