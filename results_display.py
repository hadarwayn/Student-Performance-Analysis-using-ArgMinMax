# results_display.py

import numpy as np

def display_welcome_message():
    """Prints the welcome screen for the program. (PRD Section 5.2)"""
    print("--- Student Performance Analysis Tool ---")
    print("This tool generates a dataset and uses argmin/argmax to find performers.")
    print("-" * 43)

def display_dataset_sample(scores, student_ids, num_to_show=10):
    """
    Displays a sample of the generated dataset. (PRD Section 6.1)
    """
    num_students, num_tests = scores.shape
    print("\n--- Generated Dataset Sample ---")
    print(f"Total Students: {num_students}, Total Tests: {num_tests}")
    print(f"(Showing first {min(num_to_show, num_students)} students)")

    # Create header for the tests
    header = "StudentID  | " + " | ".join(f"Test {i+1}" for i in range(num_tests))
    print(header)
    print("-" * len(header))

    # Print a row for each student in the sample
    for i in range(min(num_to_show, num_students)):
        student_id = student_ids[i]
        # Format scores, replacing nan with 'N/A' for readability
        score_str = " | ".join(
            f"{int(s):<5}" if not np.isnan(s) else "N/A  " for s in scores[i]
        )
        print(f"{student_id:<10} | {score_str}")

def display_per_test_results(results, scores, student_ids):
    """
    Displays the best and worst performer for each test. (PRD Section 6.2)
    """
    print("\n--- ANALYSIS 1 & 2: Performer Per Test ---")
    print("=" * 42)
    for res in results:
        test_num = res['test_num']
        best_idx = res['best_performer_index']
        worst_idx = res['worst_performer_index']

        if best_idx is not None:
            best_id = student_ids[best_idx]
            best_score = int(scores[best_idx, test_num-1])
            worst_id = student_ids[worst_idx]
            worst_score = int(scores[worst_idx, test_num-1])
            print(f"Test {test_num}: Highest score by {best_id} ({best_score}), "
                  f"Lowest score by {worst_id} ({worst_score})")
        else:
            print(f"Test {test_num}: All students were absent.")

def display_overall_results(results, student_ids):
    """
    Displays the most and least successful student overall. (PRD Section 6.2)
    """
    # Most successful student
    most_succ = results['most_successful']
    student_id = student_ids[most_succ['student_index']]
    win_count = most_succ['win_count']
    print("\n--- ANALYSIS 3: Most Successful Student Overall ---")
    print("=" * 51)
    print(f"StudentID {student_id} was the top performer in {win_count} test(s).")
    
    # Least successful student
    least_succ = results['least_successful']
    student_id = student_ids[least_succ['student_index']]
    fail_count = least_succ['fail_count']
    print("\n--- ANALYSIS 4: Least Successful Student Overall ---")
    print("=" * 52)
    print(f"StudentID {student_id} was the bottom performer in {fail_count} test(s).")
