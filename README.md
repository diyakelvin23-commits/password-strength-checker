# Password Strength Checker

A command-line Python program that evaluates password strength using length, character variety, common-password checks, and repeated-character detection. It provides specific improvement advice without displaying or saving the password.

## Features

- Uses Python's `getpass` module to hide password input.
- Checks for a minimum length of 12 characters.
- Checks for lowercase letters, uppercase letters, digits, and special characters.
- Rejects a short built-in list of common passwords (case-insensitive).
- Detects runs of four or more identical consecutive characters.
- Reports a score, a Weak/Medium/Strong rating, and advice for every failed check.
- Does not print or write the password to a file.

## Scoring

There are 8 possible points:

| Check | Points |
|---|---:|
| At least 12 characters | 2 |
| At least one lowercase letter | 1 |
| At least one uppercase letter | 1 |
| At least one digit | 1 |
| At least one special character | 1 |
| Not an exact match for a listed common password | 1 |
| No run of 4 or more identical consecutive characters | 1 |
| **Total** | **8** |

Ratings:

- **Weak:** 0–4 points
- **Medium:** 5–7 points
- **Strong:** 8 points

A password is rated Strong only when it passes every check. The common-password list is intentionally short for this beginner project; it is not a substitute for checking against a comprehensive breached-password database.

## Requirements

- Python 3.8 or later
- No third-party packages are required

## How to run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python password_checker.py
   ```

   On some systems, use:

   ```bash
   python3 password_checker.py
   ```

4. Type a password when prompted. The input will be hidden.
5. Read the strength rating and improvement advice.

## Test results

The following cases were evaluated using the program's `evaluate_password` function. For safety, the actual test password strings are not included in this README.

| Test case (description only) | Score | Expected rating | Result |
|---|---:|---|---|
| Common password with digits (`password123`) | 3/8 | Weak | Pass |
| Short common keyboard pattern | 2/8 | Weak | Pass |
| Mixed-case password, digits, but under 12 characters | 5/8 | Medium | Pass |
| Long password with all required character types | 8/8 | Strong | Pass |
| Long mixed password containing a run of four identical characters | 7/8 | Medium | Pass |
| 12-character uppercase, digit and symbol password with no lowercase | 7/8 | Medium | Pass |

## Security notes

- Password entry uses `getpass.getpass()`, so the typed password is not echoed in the terminal.
- The program never prints or saves the password.
- The password is evaluated in memory only. The program does not send it over a network.
- Do not use real or reused account passwords when testing a learning project.
- A strong score does not guarantee that a password has never been exposed in a data breach. Use a unique password for every account and consider a reputable password manager.

## Project structure

```text
password-strength-checker/
├── password_checker.py
└── README.md
```

## Scope and limitations

This is an educational password-complexity checker, not a complete enterprise password-auditing solution. It does not check online breach databases, estimate resistance to sophisticated guessing attacks, or enforce an organization's password policy.
