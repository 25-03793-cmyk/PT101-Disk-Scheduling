import os

MAX_REQUESTS = 50
MAX_CYLINDER = 100000


def warn(message):
    print(f"  [!] {message}")


def note(message):
    print(f"  [i] {message}")


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def get_int(prompt, low=None, high=None):
    while True:
        text = input(prompt).strip()
        if text == "":
            warn("Input cannot be empty.")
            continue
        try:
            value = int(text)
        except ValueError:
            warn("Invalid input. Please enter a whole number (no letters or decimals).")
            continue
        if low is not None and value < low:
            warn(f"Value must be at least {low}.")
            continue
        if high is not None and value > high:
            warn(f"Value must not be more than {high}.")
            continue
        return value


def get_requests(disk_min, disk_max):
    while True:
        text = input("Request queue (separate with spaces or commas): ")
        parts = text.replace(",", " ").split()

        if not parts:
            warn("Request queue cannot be empty.")
            continue
        if len(parts) > MAX_REQUESTS:
            warn(f"Too many requests. Maximum is {MAX_REQUESTS}.")
            continue

        try:
            requests = [int(p) for p in parts]
        except ValueError:
            warn("Invalid request found. Use whole numbers only.")
            continue

        bad = [r for r in requests if r < disk_min or r > disk_max]
        if bad:
            warn(f"Out of range: {bad}. Cylinders must be {disk_min} to {disk_max}.")
            continue

        if len(set(requests)) != len(requests):
            note("Duplicate cylinders detected. They will be served separately.")
        return requests


def get_direction():
    while True:
        text = input("SCAN direction - L (Left, toward min) or R (Right, toward max): ").strip().upper()
        if text in ("L", "LEFT"):
            return "L"
        if text in ("R", "RIGHT"):
            return "R"
        warn("Please type L or R.")


def get_inputs():
    from ui import heading

    clear_screen()
    heading("ENTER DISK SETTINGS")

    while True:
        disk_min = get_int("Disk minimum cylinder (e.g. 0): ", 0, MAX_CYLINDER)
        disk_max = get_int("Disk maximum cylinder (e.g. 199): ", 0, MAX_CYLINDER)
        if disk_min < disk_max:
            break
        warn("Minimum must be LESS than maximum. Please enter the range again.")

    head = get_int("Initial head position: ", disk_min, disk_max)
    requests = get_requests(disk_min, disk_max)
    direction = get_direction()
    return head, requests, disk_min, disk_max, direction
