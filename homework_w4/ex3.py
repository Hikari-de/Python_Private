# Exercise 3: Split the program into functions


def count_passed(scores: list[int], threshold: int = 5) -> int:
    """Count how many scores are greater than or equal to the threshold.

    The input list is not changed.
    """
    count = 0
    for score in scores:
        if score >= threshold:
            count += 1
    return count


def average_score(scores: list[int]) -> float | None:
    """Return the average of the scores, or None if the list is empty."""
    if not scores:
        return None
    return sum(scores) / len(scores)


# Check the results
print(count_passed([4, 5, 8], threshold=5))  # 2
print(count_passed([4, 5, 8], threshold=8))  # 1
print(count_passed([]))  # 0

# Print a simple report
scores = [4, 5, 8]
print("--- Report ---")
print("Scores:", scores)
print("Passed (>= 5):", count_passed(scores, threshold=5))
print("Passed (>= 8):", count_passed(scores, threshold=8))
print("Average score:", average_score(scores))
