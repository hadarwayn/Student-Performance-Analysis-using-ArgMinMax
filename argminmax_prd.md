# Student Performance Analysis using ArgMinMax - PRD

## 1. Product Overview

**Product Name**: Student Performance Analysis Tool  
**Purpose**: A Python application that generates synthetic student test score data and uses `argminmax` functions to identify top and bottom performers across multiple tests.

**Target Users**: Students, educators, and data analysts learning about NumPy's `argmin/argmax` functions and their practical applications in educational data analysis.

**Learning Objective**: Demonstrate how `argminmax` functions are essential for identifying positions/indices of extreme values in datasets with missing data (students not taking all tests).

---

## 2. Core Functionality

### 2.1 Synthetic Data Generation (Step 1)

**Dataset Structure**: 2D array representing student test scores
- **Rows**: Students (identified by StudentID)
- **Columns**: Tests (Test 1, Test 2, ..., Test N)
- **Values**: Scores (0-100) or NaN (student didn't take the test)

**User-Configurable Parameters**:
- **Number of Students**: 10 to 1,000 (user input)
- **Number of Tests**: 1 to 50 (user input)
- **Participation Rate**: 70% to 100% of students per test (random)
- **Score Range**: 0 to 100 (integer values)
- **StudentID Format**: Random 6-digit numbers (e.g., 123456, 987654)

**Data Characteristics**:
- Not all students participate in all tests (simulates real-world scenarios)
- Each student has a unique 6-digit StudentID
- Missing data represented as NaN (Not a Number)
- Scores are randomly distributed between 0-100

**Example Data Structure**:
```
StudentID  | Test1 | Test2 | Test3 | Test4
-----------|-------|-------|-------|-------
123456     | 85    | NaN   | 92    | 78
234567     | 92    | 88    | NaN   | 95
345678     | 78    | 95    | 85    | NaN
456789     | NaN   | 72    | 88    | 90
```

### 2.2 ArgMinMax Analysis (Step 2 & 3)

**Four Types of Analysis**:

#### Analysis 1: Best Performer Per Test
- **Goal**: Find which student got the highest score in each test
- **Method**: Use `argmax` on each test column (ignoring NaN)
- **Output**: StudentID and score of top performer for each test

#### Analysis 2: Worst Performer Per Test  
- **Goal**: Find which student got the lowest score in each test
- **Method**: Use `argmin` on each test column (ignoring NaN)
- **Output**: StudentID and score of bottom performer for each test

#### Analysis 3: Most Successful Student Overall
- **Goal**: Find student who achieved highest scores most frequently
- **Method**: Count how many times each student was the top scorer, use `argmax`
- **Output**: StudentID of most successful student with statistics

#### Analysis 4: Least Successful Student Overall
- **Goal**: Find student who achieved lowest scores most frequently  
- **Method**: Count how many times each student was the bottom scorer, use `argmax` on failure count
- **Output**: StudentID of least successful student with statistics

---

## 3. Technical Requirements

### 3.1 Technology Stack
- **Language**: Python 3.8+
- **Primary Library**: NumPy (for argmin/argmax operations)
- **Additional Libraries**: Pandas (optional, for data display)
- **No External Dependencies**: Only standard and NumPy libraries

### 3.2 Code Structure (Modular Design)

**File Organization** (each file < 100 lines):
```
argminmax/
├── main.py                    # Entry point (user interaction + orchestration)
├── data_generator.py          # Generate synthetic student data
├── argminmax_analyzer.py      # Perform argminmax analysis
├── results_display.py         # Format and display results
├── requirements.txt           # Python dependencies
└── README.md                  # Setup and usage instructions
```

### 3.3 Data Structures

**Primary Data Structure**: NumPy 2D Array
```python
scores_array: np.ndarray  # Shape: (num_students, num_tests)
                          # Contains: float values (0-100) or np.nan
student_ids: np.ndarray   # Shape: (num_students,)
                          # Contains: 6-digit integers
```

**Metadata**:
```python
{
    'num_students': int,      # Total number of students
    'num_tests': int,         # Total number of tests
    'student_ids': list,      # List of 6-digit StudentIDs
    'test_names': list,       # ['Test1', 'Test2', ...]
    'participation_rate': float  # Overall participation percentage
}
```

---

## 4. Functional Requirements

### 4.1 Data Generation (FR-1 to FR-6)

- **FR-1**: System prompts user for number of students (10-1,000)
- **FR-2**: System prompts user for number of tests (1-50)
- **FR-3**: System generates unique 6-digit StudentIDs for each student
- **FR-4**: System randomly assigns scores (0-100) to students per test
- **FR-5**: System randomly determines participation (70-100% per test)
- **FR-6**: Non-participating students have NaN scores

### 4.2 Analysis Execution (FR-7 to FR-11)

- **FR-7**: System uses `np.nanargmax` to find best performer per test (ignoring NaN)
- **FR-8**: System uses `np.nanargmin` to find worst performer per test (ignoring NaN)
- **FR-9**: System tracks which student was top performer most often
- **FR-10**: System tracks which student was bottom performer most often
- **FR-11**: System handles edge cases (all students absent, tie scores)

### 4.3 Results Display (FR-12 to FR-15)

- **FR-12**: Display generated dataset in readable table format
- **FR-13**: Show best/worst performers for each test with StudentID and score
- **FR-14**: Show overall most successful student with statistics
- **FR-15**: Show overall least successful student with statistics

---

## 5. User Experience Flow

### 5.1 Program Execution
```bash
$ python3 main.py
```

### 5.2 User Interaction Flow

1. **Welcome Screen**: Display program title and purpose
2. **Input Collection**:
   - Prompt: "Enter number of students (10-1000):"
   - Prompt: "Enter number of tests (1-50):"
3. **Data Generation**: Show progress message
4. **Data Display**: Show generated dataset (first 10 rows if large)
5. **Analysis Execution**: Run all four analyses
6. **Results Display**: Show comprehensive results with explanations

---

## 6. Output Requirements

### 6.1 Generated Dataset Display
```
Student Performance Dataset
============================
Total Students: 100
Total Tests: 5
Average Participation: 85%

StudentID  | Test1 | Test2 | Test3 | Test4 | Test5
-----------|-------|-------|-------|-------|-------
123456     | 85    | NaN   | 92    | 78    | 88
234567     | 92    | 88    | NaN   | 95    | 91
...
(Showing first 10 of 100 students)
```

### 6.2 Analysis Results Display

```
ANALYSIS 1: Best Performer Per Test
====================================
Test 1: StudentID 234567 scored 98 (highest)
Test 2: StudentID 456789 scored 99 (highest)
...

ANALYSIS 2: Worst Performer Per Test
=====================================
Test 1: StudentID 789012 scored 12 (lowest)
Test 2: StudentID 345678 scored 8 (lowest)
...

ANALYSIS 3: Most Successful Student Overall
============================================
StudentID 234567 was the top performer in 3 out of 5 tests
Average score: 94.2
Tests won: Test 1, Test 3, Test 5

ANALYSIS 4: Least Successful Student Overall
=============================================
StudentID 789012 was the bottom performer in 2 out of 5 tests
Average score: 45.3
Tests with lowest score: Test 1, Test 4
```

---

## 7. Non-Functional Requirements

### 7.1 Performance
- **NFR-1**: Handle up to 1,000 students and 50 tests efficiently (< 5 seconds)
- **NFR-2**: Memory usage proportional to dataset size

### 7.2 Usability
- **NFR-3**: Single-command execution: `python3 main.py`
- **NFR-4**: Clear prompts and input validation
- **NFR-5**: Informative error messages for invalid inputs
- **NFR-6**: Well-documented code with inline comments

### 7.3 Reliability
- **NFR-7**: Handle edge cases (all NaN, single student, single test)
- **NFR-8**: Validate user inputs and provide retry options
- **NFR-9**: Prevent duplicate StudentIDs

### 7.4 Maintainability
- **NFR-10**: Modular code structure (separate files for distinct functions)
- **NFR-11**: Each file under 100 lines of code
- **NFR-12**: Comprehensive inline documentation

---

## 8. Installation Requirements

### 8.1 Environment Setup (WSL)

**Project Directory**:
```
/mnt/c/2025AIDEV/L7/argminmax
```

**Required Commands**:
```bash
# Navigate to project directory
cd /mnt/c/2025AIDEV/L7/argminmax

# Update system
sudo apt update

# Install Python 3 (if not installed)
sudo apt install python3 python3-pip -y

# Install NumPy
pip3 install numpy

# Run the program
python3 main.py
```

### 8.2 GitHub Integration

**Repository Setup Commands**:
```bash
# Initialize git repository
git init

# Add files
git add .

# Commit
git commit -m "Initial commit: Student Performance Analysis"

# Add remote (user: hadarwayn)
git remote add origin https://github.com/hadarwayn/argminmax-analysis.git

# Push to GitHub
git push -u origin main
```

---

## 9. Educational Value - Why This Example?

### 9.1 Real-World Scenario
- **Realistic Data**: Simulates actual educational data with missing values
- **Common Problem**: Finding top/bottom performers is a frequent analysis task
- **Practical Application**: Demonstrates why you need indices (StudentIDs) not just scores

### 9.2 ArgMinMax Learning Points

**Why `argmin/argmax` instead of `min/max`?**
- `min(scores)` → 78 (just the score, but which student?)
- `argmin(scores)` → 2 (index/position, we can look up StudentID)

**Key Concept**: 
> In real-world data analysis, knowing **WHERE** (which student) is more important than **WHAT** (the score value). That's why argmin/argmax are essential!

**Handling Missing Data**:
- Uses `np.nanargmin` / `np.nanargmax` to ignore NaN values
- Demonstrates real-world data challenges (not all data points present)

### 9.3 Multiple Analysis Dimensions
1. **Per-test analysis**: Find best/worst in each individual test
2. **Aggregate analysis**: Find consistently high/low performers across all tests
3. **Statistical insights**: Participation rates, score distributions

---

## 10. Success Criteria

The project is successful if:

1. **Functionality**: All four analyses produce correct results
2. **Usability**: Non-technical users can run the program easily
3. **Educational**: Clearly demonstrates the purpose and power of argminmax
4. **Code Quality**: Well-documented, modular, maintainable code
5. **Robustness**: Handles edge cases and invalid inputs gracefully

---

## 11. Example Use Cases Demonstrated

### Use Case 1: Award Ceremony
"Which student should receive the award for best performance in Test 3?"
→ Use `argmax` to find the StudentID

### Use Case 2: Intervention Needed
"Which student consistently performs poorly and needs help?"
→ Use `argmin` across tests to identify struggling students

### Use Case 3: Overall Excellence
"Who is the star student of the semester?"
→ Count `argmax` occurrences across all tests

### Use Case 4: At-Risk Students
"Which student needs immediate academic intervention?"
→ Count `argmin` occurrences to find consistent underperformers

---

## 12. Next Steps

Upon approval of this PRD:
1. Generate Python code with modular structure
2. Create comprehensive README.md with setup instructions
3. Add inline documentation to explain each function
4. Provide GitHub commands for repository creation
5. Include example outputs and usage scenarios

---

**This PRD ensures the Student Performance Analysis tool is educationally valuable, technically sound, and easy to use for learners exploring argminmax functionality.**