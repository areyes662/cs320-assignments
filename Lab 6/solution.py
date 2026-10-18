
import random


def select_k_sorted(unsorted, k):
    try:
        size = len(unsorted)
        if size == 0:
            raise ValueError("Sequence cannot be empty")
        unsorted[0]
    except (TypeError, IndexError):
        raise ValueError("Invalid sequence")

    if k <= 0 or k > size:
        raise IndexError("k is outside the sequence")

    remaining = list(unsorted)
    position = k - 1

    while True:
        pivot = random.choice(remaining)

        smaller = []
        equal = []
        larger = []

        for value in remaining:
            if value < pivot:
                smaller.append(value)
            elif value > pivot:
                larger.append(value)
            else:
                equal.append(value)

        if position < len(smaller):
            remaining = smaller

        elif position < len(smaller) + len(equal):
            return pivot

        else:
            position -= len(smaller) + len(equal)
            remaining = larger


if __name__ == "__main__":
    numbers = [9, 2, 7, 4, 1, 8, 3]

    print(select_k_sorted(numbers, 1))
    print(select_k_sorted(numbers, 4))
    print(select_k_sorted(numbers, 7))
    print(numbers)

