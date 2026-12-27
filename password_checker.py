"""
Password Strength Checker
Evaluates password composition without displaying or storing the password.
"""

import getpass
import string

COMMON_PASSWORDS = {
    "password",
    "password123",
    "123456",
    "123456789",
    "qwerty",
    "qwerty123",
    "111111",
    "abc123",
    "letmein",
    "admin",
    "welcome",
}


def has_long_repeated_run(password: str, run_length: int = 4) -> bool:
    """Return True if the password contains 4 or more identical consecutive characters."""
    if not password:
        return False

    current_run = 1
    for index in range(1, len(password)):
        if password[index] == password[index - 1]:
            current_run += 1
            if current_run >= run_length:
                return True
        else:
            current_run = 1
    return False


def evaluate_password(password: str) -> dict:
    """
    Score a password out of 8.

    Length >= 12: 2 points.
    Lowercase, uppercase, digit, special character, not common,
    and no run of 4 identical consecutive characters: 1 point each.
    """
    checks = {
        "length": len(password) >= 12,
        "lowercase": any(char.islower() for char in password),
        "uppercase": any(char.isupper() for char in password),
        "digit": any(char.isdigit() for char in password),
        "special": any(char in string.punctuation for char in password),
        "not_common": password.casefold() not in COMMON_PASSWORDS,
        "no_long_run": not has_long_repeated_run(password),
    }

    score = (2 if checks["length"] else 0) + sum(
        1 for key, passed in checks.items() if key != "length" and passed
    )

    # Strong requires every check to pass, including the 12-character minimum.
    if score == 8:
        rating = "Strong"
    elif score >= 5:
        rating = "Medium"
    else:
        rating = "Weak"

    advice = []
    if not checks["length"]:
        advice.append("Use at least 12 characters.")
    if not checks["lowercase"]:
        advice.append("Add at least one lowercase letter (a-z).")
    if not checks["uppercase"]:
        advice.append("Add at least one uppercase letter (A-Z).")
    if not checks["digit"]:
        advice.append("Add at least one digit (0-9).")
    if not checks["special"]:
        advice.append("Add at least one special character (for example: !, @, #, or $).")
    if not checks["not_common"]:
        advice.append("Do not use a common or easily guessed password.")
    if not checks["no_long_run"]:
        advice.append("Avoid 4 or more identical characters in a row.")

    return {
        "score": score,
        "maximum_score": 8,
        "rating": rating,
        "advice": advice,
    }


def main():
    print("=== Password Strength Checker ===")
    password = getpass.getpass("Enter a password (input is hidden): ")

    result = evaluate_password(password)

    print(f"\nStrength: {result['rating']}")
    print(f"Score: {result['score']}/{result['maximum_score']}")

    if result["advice"]:
        print("\nHow to improve it:")
        for item in result["advice"]:
            print(f"- {item}")
    else:
        print("\nAll checks passed. Use a unique password and store it securely.")

    # Do not print, log, or write the password anywhere.
    password = None


if __name__ == "__main__":
    main()
