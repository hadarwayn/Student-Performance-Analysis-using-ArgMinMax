# Student Performance Analysis Tool using ArgMin/Max

## 1. Overview

This project is a Python application designed to demonstrate the practical use of `argmin` and `argmax` functions from the NumPy library. It generates a synthetic dataset of student test scores, which includes realistic challenges like missing data (students not participating in all tests), and then performs a detailed analysis to identify top and bottom performers.

The primary goal is educational: to clearly show why knowing the *position* (index) of a value is often more important than the value itself in data analysis.

---

## 2. Key Features

-   **Dynamic Data Generation**: Creates a synthetic dataset based on user inputs for the number of students and tests.
-   **Realistic Scenarios**: Simulates partial test participation, with 70% to 100% of students taking each test, representing missing data with `NaN`.
-   **Per-Test Analysis**: Identifies the students with the absolute highest and lowest scores for each individual test.
-   **Aggregate Analysis**: Determines the overall "Most Successful Student" (most top scores) and the "Least Successful Student" (most bottom scores) across all tests.
-   **Modular Codebase**: The code is cleanly separated into modules for data generation, analysis, and results display, making it easy to read and maintain.

---

## 3. Educational Value: Why ArgMin/Max?

In data analysis, we often need to know **"who" or "where"** the most important data points are, not just **"what"** they are. This is the fundamental concept this project demonstrates.

-   `max(scores)` would tell you the highest score was `99`, but not which student achieved it.
-   `argmax(scores)` tells you the **index** (the row number) of the student who scored 99, allowing you to look up their StudentID.

This tool makes it clear that in real-world scenarios—like finding an award winner or a student who needs intervention—`argmin` and `argmax` are essential for turning raw data into actionable insights.

---

## 4. Technology Stack

-   **Language**: Python 3.8+
-   **Core Library**: NumPy (for numerical operations, array manipulation, and `nanargmin`/`nanargmax` functions)
-   **Environment**: Developed and tested on Windows Subsystem for Linux (WSL).

---

## 5. Installation and Setup

Follow these steps in your WSL terminal to set up and run the project.

**1. Clone the Repository (or place the files in a directory)**
   Navigate to your development folder and create the project directory.

**2. Navigate to the Project Directory**
   ```bash
   cd /path/to/your/project/argminmax
