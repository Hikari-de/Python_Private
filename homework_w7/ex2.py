import numpy as np

scores = np.array([[8, 6, 7], [5, 9, 8], [6, 7, 9], [9, 8, 7]], dtype=float)

student_means = scores.mean(axis=1)
subject_means = scores.mean(axis=0)
high_scores = scores[scores >= 8]

print("Exercise 2: Averages and filtering")
print("Average per student:", student_means)
print("Average per subject:", subject_means)
print("Scores of 8 or higher:", high_scores)
