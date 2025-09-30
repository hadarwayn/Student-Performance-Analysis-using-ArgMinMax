# argminmax_analyzer.py

import numpy as np

def analyze_performers_per_test(scores_array):
    """
    Finds the best and worst performer for each individual test.
    This fulfills requirements FR-7 and FR-8.
    """
    num_tests = scores_array.shape[1]
    results = []

    for test_index in range(num_tests):
        test_scores = scores_array[:, test_index]

        # FR-11: Handle edge case where all students were absent for a test.
        if np.all(np.isnan(test_scores)):
            best_student_index, worst_student_index = None, None
        else:
            # Use nanargmax/nanargmin to ignore NaN values.
            best_student_index = np.nanargmax(test_scores)
            worst_student_index = np.nanargmin(test_scores)
        
        results.append({
            'test_num': test_index + 1,
            'best_performer_index': best_student_index,
            'worst_performer_index': worst_student_index
        })
    return results

def analyze_overall_performance(scores_array):
    """
    Finds the most and least successful student overall by counting wins/losses.
    This fulfills requirements FR-9 and FR-10.
    """
    num_students = scores_array.shape[0]
    win_counts = np.zeros(num_students)
    fail_counts = np.zeros(num_students)

    # Get the per-test results first.
    per_test_results = analyze_performers_per_test(scores_array)

    for result in per_test_results:
        # Tally the wins and fails.
        if result['best_performer_index'] is not None:
            win_counts[result['best_performer_index']] += 1
        if result['worst_performer_index'] is not None:
            fail_counts[result['worst_performer_index']] += 1

    # Use argmax on the counts to find the student with the most wins/fails.
    most_successful_index = np.argmax(win_counts)
    least_successful_index = np.argmax(fail_counts)

    overall_results = {
        'most_successful': {
            'student_index': most_successful_index,
            'win_count': int(win_counts[most_successful_index])
        },
        'least_successful': {
            'student_index': least_successful_index,
            'fail_count': int(fail_counts[least_successful_index])
        }
    }
    return overall_results
