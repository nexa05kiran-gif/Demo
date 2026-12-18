import sys
import time

# Terminal Colors
PINK = "\033[95m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
BOLD = "\033[1m"
RESET = "\033[0m"


def type_text(text, color=RESET, delay=0.05):
    sys.stdout.write(color)
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(RESET + "\n")


# Clear terminal screen
print("\033c", end="")

type_text("Initializing Apology Protocol...", CYAN, 0.04)
time.sleep(0.5)

# Loading bar animation
for i in range(1, 21):
    bar = "█" * i + "-" * (20 - i)
    sys.stdout.write(f"\r{YELLOW}Loading sincerity: [{bar}] {i*5}%{RESET}")
    sys.stdout.flush()
    time.sleep(0.06)

print("\n\n" + "=" * 45)
time.sleep(0.5)

# Main Apology Message
type_text("Hey Bestie,", PINK + BOLD, 0.06)
time.sleep(0.6)

type_text(
    "I'm really sorry for pulling my hand away the other day.", RESET, 0.04
)
time.sleep(0.5)

type_text("It came out completely wrong—I didn't mean to", RESET, 0.04)
type_text("make you feel weird or hurt at all.", RESET, 0.04)
time.sleep(0.7)

type_text(
    "These past 5 days have felt super off without our normal vibe.",
    CYAN,
    0.04,
)
time.sleep(0.6)

type_text("You're my best friend, and I genuinely miss you.", PINK, 0.05)
time.sleep(0.8)

print("=" * 45 + "\n")
type_text("So... am I forgiven? 🤝✨", GREEN + BOLD, 0.06)