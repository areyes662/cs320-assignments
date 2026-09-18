def move_up(heap, position):
    # Move a value upward until heap order is restored
    while position > 0:
        parent = (position - 1) // 2

        if not heap[position] > heap[parent]:
            break

        temporary = heap[position]
        heap[position] = heap[parent]
        heap[parent] = temporary

        position = parent


def insert(h, value):
    # Add a value to the heap and move it to its correct position
    if h is None:
        raise ValueError("no heap")
        
    if value is None:
        raise ValueError("null key")

    try:
        if len(h) > 0:
            value > h[0]

        h.append(value)
        move_up(h, len(h) - 1)

    except Exception as error:
        raise Exception("heap error") from error


def move_down(heap, position):
    # Move a value downward until the max-heap order is restored
    while True:
        left = (2 * position) + 1
        right = (2 * position) + 2

        if left >= len(heap):
            break

        larger_child = left

        if right < len(heap) and heap[right] > heap[left]:
            larger_child = right

        if not heap[larger_child] > heap[position]:
            break

        temporary = heap[position]
        heap[position] = heap[larger_child]
        heap[larger_child] = temporary

        position = larger_child


def extract(h):
    # Remove and return the largest value stored at the heap's root
    if h is None:
        raise ValueError("no heap")

    if len(h) == 0:
        raise ValueError("empty heap")


    try:
        maximum = h[0]
        final_value = h.pop()

        if len(h) > 0:
            h[0] = final_value
            move_down(h, 0)

        return maximum

    except Exception as error:
        raise Exception("heap_error") from error
