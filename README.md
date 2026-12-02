# Login Attempt Control System

A Python script built for **Task 5** of the VirtualWorks Cyber Security Internship. It enforces a failed-attempt limit and temporarily locks access after repeated incorrect passwords to mitigate brute-force attempts.

## Features
- **Failed Attempt Tracking:** Counts consecutive failed login attempts per user.
- **Temporary Lockout:** Restricts login attempts for a set cooldown period once the threshold is reached.
- **Automatic Reset:** Clears failed attempt counters on successful login or once the lockout timer expires.

## How to Run
```bash
