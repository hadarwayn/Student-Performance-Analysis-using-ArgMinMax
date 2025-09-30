# data_generator.py

import numpy as np

def generate_student_ids(num_students):
    """
    Generates a list of unique, random 6-digit student IDs.
    This fulfills requirement FR-3.
    """
    # Use a set to prevent duplicate IDs, as per NFR-9.
    student_ids = set()
    while len(student_ids) < num_students:
        student_id = np.random.randint(100000, 999999)
        student_ids.add(student_id)
    return np.array(list(student_ids))

def create_scores_dataset(num_students, num_tests):
    """
    Creates a 2D NumPy array for student scores with missing data (NaN).
    This fulfills requirements FR-4, FR-5, and FR-6.
    """
    # Start with a grid full of NaN (Not a Number) values.
    scores_array = np.full((num_students, num_tests), np.nan)

    # FR-5: Loop through each test to assign scores to a random subset of students.
    for test_index in range(num_tests):
        # Determine a random participation rate for this test (70-100%).
        participation_rate = np.random.randint(70, 101) / 100.0
        num_participants = int(num_students * participation_rate)

        # Randomly select the students who will participate in this test.
        participant_indices = np.random.choice(
            num_students, num_participants, replace=False
        )

        # FR-4: Assign a random score (0-100) to each participant.
        for student_index in participant_indices:
            score = np.random.randint(0, 101)
            scores_array[student_index, test_index] = score

    return scores_array
