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

