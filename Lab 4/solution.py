from collections import deque


def longest_path(torus):
    # Return a longest increasing path through the torus
    if torus is None:
        raise ValueError("bad_torus")

    try:
        row_count = len(torus)
        column_count = len(torus[0]) if row_count else 0
    except (TypeError, IndexError) as error:
        raise ValueError("bad_torus") from error

    if row_count == 0 or column_count == 0:
        raise ValueError("bad_torus")

    incoming = [
        [0 for _ in range(column_count)]
        for _ in range(row_count)
    ]

    route_length = [
        [1 for _ in range(column_count)]
        for _ in range(row_count)
    ]

    predecessor = [
        [None for _ in range(column_count)]
        for _ in range(row_count)
    ]

    for row in range(row_count):
        for column in range(column_count):
            neighbors = _neighbors(
                row,
                column,
                row_count,
                column_count,
            )

            for next_row, next_column in neighbors:
                current_value = torus[row][column]
                neighbor_value = torus[next_row][next_column]

                if neighbor_value < current_value:
                    incoming[row][column] += 1

    frontier = deque()

    for row in range(row_count):
        for column in range(column_count):
            if incoming[row][column] == 0:
                frontier.append((row, column))

    best_end = None
    best_length = 1

    while frontier:
        row, column = frontier.popleft()

        if route_length[row][column] > best_length:
            best_length = route_length[row][column]
            best_end = (row, column)

        neighbors = _neighbors(
            row,
            column,
            row_count,
            column_count,
        )

        for next_row, next_column in neighbors:
            current_value = torus[row][column]
            next_value = torus[next_row][next_column]

            if next_value <= current_value:
                continue

            new_length = route_length[row][column] + 1

            if new_length > route_length[next_row][next_column]:
                route_length[next_row][next_column] = new_length
                predecessor[next_row][next_column] = (row, column)

            incoming[next_row][next_column] -= 1

            if incoming[next_row][next_column] == 0:
                frontier.append((next_row, next_column))

    if best_end is None:
        return []

    trail = []
    current = best_end

    while current is not None:
        trail.append(current)

        row, column = current
        current = predecessor[row][column]

    trail.reverse()
    return trail


def _neighbors(row, column, row_count, column_count):
    # Return the distinct neighbors of a position in the torus
    nearby = {
        ((row - 1) % row_count, column),
        ((row + 1) % row_count, column),
        (row, (column - 1) % column_count),
        (row, (column + 1) % column_count),
    }

    nearby.discard((row, column))
    return nearby
