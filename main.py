#!/usr/bin/env python3
"""make.fun bounty entry: The Funniest Sick-Day Excuse.

The funniest sick-day excuse, in one line. Believable enough
to send, funny enough to get caught — and worth it anyway.
"""

EXCUSE = "I cannot come in today: my bed has filed a formal complaint, my blanket has taken me hostage, and negotiations are ongoing — HR has been notified."


def excuse():
    """Return the funniest sick-day excuse."""
    return EXCUSE


def main():
    print(excuse())


if __name__ == "__main__":
    main()
