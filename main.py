from fcfs import fcfs
from sstf import sstf
from scan import scan

from validation import get_int, get_inputs
from ui import (
    clear_screen, pause, paint, heading, box_top, box_row,
    BOLD, DIM, GREEN, RED, show_result, print_comparison,
    show_guide, show_menu
)


def get_path(choice, head, requests, disk_min, disk_max, direction):
    if choice == 1:
        return "FCFS", fcfs(head, requests)
    if choice == 2:
        return "SSTF", sstf(head, requests)
    where = "toward max" if direction == "R" else "toward min"
    return f"SCAN (Elevator, {where})", scan(
        head, requests, disk_min, disk_max, direction
    )


TEST_CASES = [
    ("Textbook Sample, direction R", 79, [26, 47, 34, 53, 79, 100, 95, 85], 0, 199, "R", (168, 95, 293)),
    ("Textbook Sample, direction L", 79, [26, 47, 34, 53, 79, 100, 95, 85], 0, 199, "L", (168, 95, 179)),
    ("Duplicate Requests", 40, [60, 90, 40, 20, 40], 0, 99, "R", (140, 120, 138)),
    ("Boundary Request", 15, [50, 0, 25], 0, 50, "R", (110, 85, 85)),
]


def run_tests():
    heading("BUILT-IN TEST CASES (expected vs actual)")

    passed = 0
    total_checks = 0
    for number, (desc, head, reqs, lo, hi, direction, expected) in enumerate(TEST_CASES, start=1):
        print(f"\n{paint(f'Test {number}: {desc}', BOLD)}")
        print(f"  Head={head}  Range={lo}-{hi}  Direction={direction}")
        print(f"  Requests={reqs}")
        print("  +-----------+----------+--------+--------+")
        print("  | Algorithm | Expected | Actual | Result |")
        print("  +-----------+----------+--------+--------+")
        for choice, label, exp in zip((1, 2, 3), ("FCFS", "SSTF", "SCAN"), expected):
            _, path = get_path(choice, head, reqs, lo, hi, direction)
            from ui import total_movement
            actual = total_movement(head, path)
            ok = actual == exp
            passed += ok
            total_checks += 1
            result = paint(f"{'PASS' if ok else 'FAIL':^6}", GREEN if ok else RED)
            print(f"  | {label:<9} | {exp:^8} | {actual:^6} | {result} |")
        print("  +-----------+----------+--------+--------+")

    print()
    box_top()
    color = GREEN if passed == total_checks else RED
    box_row(f"{passed} of {total_checks} checks passed", BOLD, color)
    box_row("A test passes when actual movement = expected movement.", DIM)
    box_top()


def main():
    head, requests, disk_min, disk_max, direction = get_inputs()

    while True:
        clear_screen()
        show_menu(head, requests, disk_min, disk_max, direction)
        choice = get_int("\nSelect option (1-8): ", 1, 8)

        if choice in (1, 2, 3):
            clear_screen()
            name, path = get_path(choice, head, requests, disk_min, disk_max, direction)
            show_result(name, head, requests, path, disk_min, disk_max)
            pause()
        elif choice == 4:
            clear_screen()
            print_comparison(head, requests, disk_min, disk_max, direction)
            pause()
        elif choice == 5:
            clear_screen()
            run_tests()
            pause()
        elif choice == 6:
            head, requests, disk_min, disk_max, direction = get_inputs()
        elif choice == 7:
            clear_screen()
            show_guide()
            pause()
        else:
            print("\nThank you for using the Disk Scheduling Simulator!")
            break


if __name__ == "__main__":
    try:
        main()
    except EOFError:
        print("\n[!] Input ended unexpectedly. Please run the program again.")
    except KeyboardInterrupt:
        print("\n\nProgram stopped.")
