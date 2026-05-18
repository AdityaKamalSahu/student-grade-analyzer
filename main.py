import numpy as np

scores = np.random.randint(0, 101, size=50)

print("Student Scores:")
print(scores)

print("\nStatistics:")
print("Mean:", np.mean(scores))
print("Median:", np.median(scores))
print("Highest Score:", np.max(scores))
print("Lowest Score:", np.min(scores))

fail_students = scores[scores < 40]

distinction_students = scores[scores > 85]

print("\nFailed Students Scores:")
print(fail_students)

print("\nDistinction Students Scores:")
print(distinction_students)

normalized_scores = scores / 100

print("\nNormalized Scores:")
print(normalized_scores)

reshaped_scores = scores.reshape(5, 10)

print("\nReshaped Scores (5x10):")
print(reshaped_scores)

row_averages = np.mean(reshaped_scores, axis=1)

print("\nRow-wise Averages:")
print(row_averages)