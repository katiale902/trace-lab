"""Only built-in fictional training data; no filesystem scanning."""
import json
from privacy_review import review_text

def main():
    examples = {
        "fixture-a": "Contact learner@example.invalid or 202-555-0101",
        "fixture-b": "synthetic ssn-shape 000-12-3456; password=FICTIONAL_ONLY",
        "fixture-c": "test card 4111 1111 1111 1111",
        "fixture-d": "The draft has no contact details.",
    }
    print(json.dumps({key: review_text(text) for key, text in examples.items()}, indent=2))

if __name__ == "__main__":
    main()
