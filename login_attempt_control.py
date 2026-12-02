import time


MAX_FAILED_ATTEMPTS = 3
LOCKOUT_SECONDS = 15

# Demo credential store (username -> password)
USERS = {
    "admin": "Secur3Pass!2026",
    "student": "CyberLab@123",
}

# Track failed attempts and lockout expiry timestamps per username
failed_attempts = {}
lockout_until = {}


def check_login(username: str, password: str) -> tuple[bool, str]:
    now = time.time()
    user = username.strip()

    if user in lockout_until:
        remaining = int(lockout_until[user] - now)
        if remaining > 0:
            return False, f"Account temporarily locked. Try again in {remaining} seconds."
        else:
            del lockout_until[user]
            failed_attempts[user] = 0

    expected_password = USERS.get(user)
    if expected_password is not None and password == expected_password:
        failed_attempts[user] = 0
        return True, f"Login successful. Welcome, {user}!"

    attempts = failed_attempts.get(user, 0) + 1
    failed_attempts[user] = attempts

    if attempts >= MAX_FAILED_ATTEMPTS:
        lockout_until[user] = now + LOCKOUT_SECONDS
        return (
            False,
            f"Too many failed attempts ({attempts}). Access restricted for {LOCKOUT_SECONDS} seconds.",
        )

    left = MAX_FAILED_ATTEMPTS - attempts
    return False, f"Invalid credentials. {left} attempt(s) remaining before temporary lockout."


def main() -> None:
    print("=== Login Attempt Control System ===")
    print(f"Policy: {MAX_FAILED_ATTEMPTS} failed attempts trigger a {LOCKOUT_SECONDS}s temporary lockout.")
    print("Demo users: admin / student (type 'exit' as username to quit)\n")

    while True:
        username = input("Username: ").strip()
        if username.lower() == "exit":
            print("Exiting.")
            break
        password = input("Password: ")

        success, message = check_login(username, password)
        print(message)
        if success:
            break
        print()


if __name__ == "__main__":
    main()
