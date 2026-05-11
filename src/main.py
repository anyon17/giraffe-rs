import random
from game import Game


def is_palindrome(value: str) -> bool:
    """Return True if the given string is a palindrome, ignoring case and spaces."""
    cleaned = "".join(ch.lower() for ch in value if ch.isalnum())
    return cleaned == cleaned[::-1]


def get_greeting(name: str) -> str:
    """Return a personalized greeting message for the given name."""
    return f"Hello, {name}! Welcome to the Asteroid Game."


def print_hello_michael() -> None:
    """Print a fixed greeting for Michael."""
    print("Hello, Michael")


def print_greeting(name: str) -> None:
    """Print a personalized greeting by calling get_greeting."""
    print(get_greeting(name))


def call_print_hello_michael() -> None:
    """Call the print_hello_michael helper."""
    print_hello_michael()


def print_greeting_again(name: str) -> None:
    """Print the greeting again using the same helper."""
    print_greeting(name)


# this is where the magic happens
if __name__ == "__main__":
    print(f"Random number: {random.randint(1, 100)}")
    print("Hello, World!")
    print("Hello, Avinash")
    call_print_hello_michael()
    print_greeting("Michael")
    print_greeting_again("Michael")
    game = Game()
    game.run()
