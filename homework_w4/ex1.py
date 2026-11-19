# Exercise 1: Complete the function


def average_score(scores):
    """Return the average of the scores, or None if the list is empty."""
    if len(scores) == 0:
        return None
    return sum(scores) / len(scores)


print(average_score([8, 7, 9]))  # 8.0
print(average_score([10]))  # 10.0
print(average_score([]))  # None
