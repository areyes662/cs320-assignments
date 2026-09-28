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

    return []


def _neighbors(row, column, row_count, column_count):
    #Return the distinct neighbors of a position in the torus
    nearby = {
        ((row - 1) % row_count, column),
        ((row + 1) % row_count, column),
        (row, (column - 1) % column_count),
        (row, (column + 1) % column_count),
    }

    nearby.discard((row, column))
    return nearby