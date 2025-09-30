# main.py

# Import functions from the other modules we created.
from data_generator import generate_student_ids, create_scores_dataset
from argminmax_analyzer import analyze_performers_per_test, analyze_overall_performance
from results_display import (
    display_welcome_message,
    display_dataset_sample,
    display_per_test_results,
    display_overall_results
)

def get_user_input(prompt, min_val, max_val):
    """
    Prompts the user for input and validates it.
    This fulfills requirements FR-1, FR-2 and NFR-4, NFR-5, NFR-8.
    """
    while True:
        try:
            value = int(input(prompt))
            if min_val <= value <= max_val:
                return value
            else:
                print(f"Error: Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("Error: Invalid input. Please enter a whole number.")

def main():
    """The main function to run the application."""
    # 1. Welcome Screen (from results_display)
    display_welcome_message()

    # 2. Input Collection
    prompt1 = f"Enter the number of students ({10}-{1000}): "
    num_students = get_user_input(prompt1, 10, 1000)

    prompt2 = f"Enter the number of tests ({1}-{50}): "
    num_tests = get_user_input(prompt2, 1, 50)

    # 3. Data Generation (from data_generator)
    print("\nGenerating synthetic data...")
    student_ids = generate_student_ids(num_students)
    scores_array = create_scores_dataset(num_students, num_tests)

    # 4. Data Display (from results_display)
    display_dataset_sample(scores_array, student_ids)

    # 5. Analysis Execution (from argminmax_analyzer)
    print("\nAnalyzing performance...")
    per_test_results = analyze_performers_per_test(scores_array)
    overall_results = analyze_overall_performance(scores_array)

    # 6. Results Display (from results_display)
    display_per_test_results(per_test_results, scores_array, student_ids)
    display_overall_results(overall_results, student_ids)

    print("\n--- Analysis Complete ---")

# This standard Python construct ensures that the `main()` function is called
# only when the script is executed directly.
if __name__ == "__main__":
    main()
