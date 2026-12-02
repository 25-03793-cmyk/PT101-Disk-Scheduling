import os
import sys
import textwrap

from validation import MAX_REQUESTS

CHART_WIDTH = 50
WIDTH = 60
INNER = WIDTH - 2
LINE = "=" * WIDTH
DASH = "-" * WIDTH

RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"

if os.name == "nt":
    os.system("")

USE_COLOR = (sys.stdout.isatty() or bool(os.environ.get("FORCE_COLOR"))) \
    and not os.environ.get("NO_COLOR")


def paint(text, *codes):
    if not USE_COLOR or not codes:
        return text
    return "".join(codes) + text + RESET


def warn(message):
    print(paint(f"  [!] {message}", YELLOW))


def note(message):
    print(paint(f"  [i] {message}", DIM))


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input(paint("\nPress Enter to go back to the menu...", DIM))


def heading(title):
    print("\n" + paint(title, BOLD, CYAN))
    print(paint(DASH, DIM))


def box_top():
    print("+" + "-" * INNER + "+")


def box_row(text="", *codes):
    print("| " + paint(f"{text:<{INNER - 2}}", *codes) + " |")


def box_kv(label, value, *codes):
    lines = textwrap.wrap(str(value), INNER - 2 - 20) or [""]
    for i, part in enumerate(lines):
        left = f"{label:<18}: " if i == 0 else " " * 20
        box_row(left + part, *codes)


def banner(title, subtitle=""):
    box_top()
    box_row()
    print("|" + paint(f"{title:^{INNER}}", BOLD, CYAN) + "|")
    if subtitle:
        print("|" + paint(f"{subtitle:^{INNER}}", DIM) + "|")
    box_row()
    box_top()


def total_movement(head, path):
    total = 0
    current = head
    for cylinder, _ in path:
        total += abs(cylinder - current)
        current = cylinder
    return total


def show_steps(head, path):
    heading("STEP-BY-STEP MOVEMENT")
    print("+------+--------+--------+----------+---------------------+")
    print("| Step |  From  |   To   | Movement | Note                |")
    print("+------+--------+--------+----------+---------------------+")
    current = head
    for i, (cylinder, is_request) in enumerate(path, start=1):
        move = abs(cylinder - current)
        label = "Request served" if is_request else "Disk boundary"
        row = f"| {i:^4} | {current:^6} | {cylinder:^6} | {move:^8} | {label:<19} |"
        print(row if is_request else paint(row, YELLOW))
        current = cylinder
    print("+------+--------+--------+----------+---------------------+")


def show_chart(head, path, disk_min, disk_max):
    def position(cylinder):
        return round((cylinder - disk_min) / (disk_max - disk_min) * (CHART_WIDTH - 1))

    left = str(disk_min)
    right = str(disk_max)

    heading("MOVEMENT CHART")
    print(" " * 10 + left + right.rjust(CHART_WIDTH - len(left)))
    print(" " * 9 + "+" + "-" * CHART_WIDTH + "+")

    stops = [("Start", head)] + [(f"Step {i}", c) for i, (c, _) in enumerate(path, start=1)]
    previous = None
    for label, cylinder in stops:
        row = [" "] * CHART_WIDTH
        if previous is not None:
            a, b = sorted((position(previous), position(cylinder)))
            for x in range(a, b + 1):
                row[x] = "."
        row[position(cylinder)] = "*"

        drawn = ""
        for ch in row:
            if ch == "*":
                drawn += paint(ch, BOLD, YELLOW)
            elif ch == ".":
                drawn += paint(ch, DIM)
            else:
                drawn += ch
        print(f"{label:<8} |{drawn}| {cylinder}")
        previous = cylinder

    print(" " * 9 + "+" + "-" * CHART_WIDTH + "+")
    print(paint("          *  head position     .  path travelled", DIM))


def show_summary(name, head, path, requests):
    service = [cylinder for cylinder, is_request in path if is_request]
    total = total_movement(head, path)
    average = total / len(requests)

    print()
    box_top()
    box_row(f"RESULT: {name}", BOLD, CYAN)
    box_top()
    box_kv("Service Order", service)
    box_kv("Total Movement", f"{total} cylinders", BOLD, GREEN)
    box_kv("Average Movement", f"{average:.2f} cylinders")
    box_top()
    return total


def show_result(name, head, requests, path, disk_min, disk_max):
    heading(f"DISK SCHEDULING - {name}")
    print(f"Disk range    : {disk_min} to {disk_max}")
    print(f"Initial head  : {head}")
    print(f"Request queue : {requests}")

    show_steps(head, path)
    show_chart(head, path, disk_min, disk_max)
    return show_summary(name, head, path, requests)


def short(name):
    return name.split(" ")[0]


def print_comparison(head, requests, disk_min, disk_max, direction):
    from main import get_path

    results = []
    for choice in (1, 2, 3):
        name, path = get_path(choice, head, requests, disk_min, disk_max, direction)
        results.append((name, path, total_movement(head, path)))

    heading("COMPARISON OF ALGORITHMS")
    print(f"Initial head  : {head}      Range : {disk_min} to {disk_max}")
    print(f"Request queue : {requests}")

    for name, path, total in results:
        order = [c for c, is_req in path if is_req]
        print(f"\n{paint(name, BOLD)}")
        print(f"  Service order : {order}")
        print(f"  Total         : {total}")

    best_total = min(total for _, _, total in results)
    worst_total = max(total for _, _, total in results)
    bar_max = 30

    heading("SUMMARY TABLE")
    print("+------------------------------+----------------+------------------+")
    print("| Algorithm                    | Total Movement | Average Movement |")
    print("+------------------------------+----------------+------------------+")
    for name, _, total in results:
        row = f"| {name:<28} | {total:^14} | {total / len(requests):^16.2f} |"
        print(paint(row, GREEN) if total == best_total else row)
    print("+------------------------------+----------------+------------------+")

    heading("TOTAL MOVEMENT (shorter bar is better)")
    for name, _, total in results:
        length = round(total / worst_total * bar_max) if worst_total else 0
        bar = "#" * max(length, 1)
        line = f"  {short(name):<5} {bar:<{bar_max}} {total}"
        print(paint(line, GREEN) if total == best_total else line)

    ranking = sorted(results, key=lambda r: r[2])
    print("\nRanking : " + "  <  ".join(f"{short(n)} ({t})" for n, _, t in ranking))

    winners = [short(name) for name, _, total in results if total == best_total]
    print()
    box_top()
    if len(winners) == 3:
        box_row("All three gave the same total head movement.", BOLD, GREEN)
    else:
        box_row(f"Lowest: {' and '.join(winners)}  ({best_total} cylinders)", BOLD, GREEN)
    box_row("SSTF is usually lowest but can starve far requests.", DIM)
    box_row("SCAN is fairer: every request is eventually reached.", DIM)
    box_top()


def show_guide():
    heading("HOW TO USE THE PROGRAM")
    print("  1. Enter the disk settings when the program starts.")
    print("  2. Choose FCFS, SSTF, or SCAN from the menu to see one result.")
    print("  3. Choose 'Compare Algorithms' to see all three side by side.")
    print("  4. Choose 'Run Built-in Test Cases' to check the program.")
    print("  5. Choose 'Enter New Settings' to try a different set of inputs.")

    heading("REQUIRED INPUTS")
    print("  Disk Minimum   : lowest cylinder number.")
    print("  Disk Maximum   : highest cylinder number.")
    print("  Initial Head   : starting position of the disk head.")
    print("  Request Queue  : list of cylinder requests.")
    print("  SCAN Direction : L (Left) or R (Right).")
    print()
    print("  Input conditions:")
    print("   - Enter whole numbers only.")
    print("   - Requests must be within the disk range.")
    print("   - The request queue cannot be empty.")
    print(f"   - A maximum of {MAX_REQUESTS} requests is allowed.")
    print("   - Duplicate requests are permitted.")

    heading("MAIN MENU OPTIONS")
    print("  1  FCFS - processes requests in arrival order.")
    print("  2  SSTF - processes the nearest pending request.")
    print("  3  SCAN - moves toward the disk boundary before reversing.")
    print("  4  Compare Algorithms - compares all three algorithms.")
    print("  5  Run Built-in Test Cases - checks predefined test scenarios.")
    print("  6  Enter New Settings - changes the disk configuration.")
    print("  7  Guidelines / FAQs - displays program instructions.")
    print("  8  Exit - closes the program.")

    heading("TERMS")
    print("  From              : previous head position.")
    print("  To                : next cylinder position.")
    print("  Movement          : distance traveled between positions.")
    print("  Total Movement    : sum of all head movements.")
    print("  Average Movement  : total movement divided by request count.")
    print("  Movement Chart    : visual representation of head positions.")
    print()
    print("  Individual Movement = |Next Cylinder - Current Cylinder|")
    print("  Average Movement    = Total Head Movement / Number of Requests")

    heading("FREQUENTLY ASKED QUESTIONS")
    print("Q1. What is FCFS?")
    print("    First-Come First-Served. Requests are served in the order they")
    print("    arrived. It is simple and fair, but the head may move a lot.")
    print()
    print("Q2. What is SSTF?")
    print("    Shortest Seek Time First. The head always goes to the nearest")
    print("    pending request. It usually gives low movement, but far requests")
    print("    may wait a long time (starvation).")
    print()
    print("Q3. What is SCAN (Elevator)?")
    print("    The head moves in one direction serving requests, reaches the")
    print("    disk boundary, then reverses and serves the rest, like an elevator.")
    print()
    print("Q4. Why does SCAN go to the boundary even if there is no request there?")
    print("    In this project the head must reach the disk boundary before it")
    print("    reverses, as required by the guideline.")
    print()
    print("Q5. How is the movement computed?")
    print("    Movement = |next cylinder - current cylinder|. The total is the")
    print("    sum of the movement of every step.")
    print()
    print("Q6. What if two requests are equally near in SSTF?")
    print("    The request that came first in the queue is chosen.")
    print()
    print("Q7. Can I enter the same cylinder twice?")
    print("    Yes. Each one is served separately, and the movement is 0 if the")
    print("    head is already on that cylinder.")
    print()
    print("Q8. Which algorithm is the best?")
    print("    It depends on the input. Use 'Compare Algorithms' to see which")
    print("    one gives the lowest total head movement for your data.")
    print()
    print("Q9. What are the built-in test cases for?")
    print("    They compare the expected totals with the program's actual")
    print("    totals (PASS/FAIL) and serve as testing evidence.")


def show_menu(head, requests, disk_min, disk_max, direction):
    banner("DISK SCHEDULING SIMULATOR", "FCFS  |  SSTF  |  SCAN (Elevator)")
    status = (f"Head {head}   Range {disk_min}-{disk_max}   "
              f"Direction {direction}   Requests {len(requests)}")
    print(paint(f"{status:^{WIDTH}}", DIM))

    heading("MAIN MENU")
    print(f"  {'Algorithms':<30}{'Tools'}")
    print(f"  {'[1] FCFS':<30}[5] Run Built-in Test Cases")
    print(f"  {'[2] SSTF':<30}[6] Enter New Settings")
    print(f"  {'[3] SCAN (Elevator)':<30}[7] Guidelines / FAQs")
    print(f"  {'[4] Compare Algorithms':<30}[8] Exit")
