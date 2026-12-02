# PT101 Disk Scheduling Algorithms

A Python-based disk scheduling simulator developed for **PT 101 – Platform Technologies**. This project demonstrates and compares three disk scheduling algorithms: First Come, First Served (FCFS), Shortest Seek Time First (SSTF), and SCAN (Elevator).

## Project Overview

Disk scheduling is an important operating system concept that determines the order in which disk I/O requests are processed. 

This project allows users to enter disk parameters, execute different scheduling algorithms, view the order of requests, calculate total head movement, and compare algorithm performance.

## Features

- **FCFS (First Come, First Served):** Processes disk requests in the order they arrive.
- **SSTF (Shortest Seek Time First):** Selects the pending request closest to the current disk head position.
- **SCAN (Elevator):** Moves the disk head in the selected direction, reaches the disk boundary, and then reverses direction.
- **Input Validation:** Checks user inputs, cylinder ranges, and scheduling parameters.
- **Movement Calculation:** Displays the head movement for each step and calculates the total movement.
- **Algorithm Comparison:** Compares the total head movement of FCFS, SSTF, and SCAN.
- **Built-in Test Cases:** Provides sample scenarios to test algorithm correctness.
- **User Guide:** Includes instructions and guidelines for using the program.

## Technologies Used

- Python 3
- Visual Studio Code
- Git and GitHub

## How to Use

1. Launch the program.
2. Choose an algorithm from the main menu.
3. Enter the initial disk head position.
4. Enter the disk request queue.
5. Specify the minimum and maximum cylinder values.
6. For SCAN, select the initial direction (Left or Right).
7. View the service sequence, individual head movements, and total head movement.
8. Use the comparison feature to evaluate the algorithms.


| Member | Role | Responsibilities |
|---|---|---|
| Alison G. Tatlonghari | Project Manager / Fullstack Developer | Main program integration, SCAN algorithm, and input validation |
| Jelian Ley Bognalos | Backend Developer | FCFS algorithm implementation |
| Aeron Guerra | Backend Developer | SSTF algorithm implementation |
| Mark Dwayne Ocampo | Frontend Developer | Console interface and display functions |

## Academic Information

**Course:** PT 101 – Platform Technologies  
**Project:** Disk Scheduling Algorithms  
**Institution:** Batangas State University – The National Engineering University

---
