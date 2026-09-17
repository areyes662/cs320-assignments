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
    if value is None:
        raise ValueError("null_key")

    try:
        if len(h) > 0:
            value > h[0]

        h.append(value)
        move_up(h, len(h) - 1)

    except Exception as error:
        raise Exception("heap_error") from error