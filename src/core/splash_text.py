SPLASH_PATH = "../data/splash_text.txt"

def get_splash_text() -> str:
    """Retrieve a random splash text from the splash text file."""
    import random

    try:
        with open(SPLASH_PATH, "r") as f:
            splash_texts = [line.strip() for line in f if line.strip()]
        return random.choice(splash_texts) if splash_texts else "???"
    except FileNotFoundError:
        return "???"