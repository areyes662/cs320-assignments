POSSIBLE_MOVES = (
    (-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1),
)


def knights_tour(n, pos):

    if n < 5:
        raise ValueError("The board must be 5 or larger")

    try:
        start_row, start_col = pos
    except (TypeError, ValueError):
        raise TypeError("pos must contain exactly two values")
    
    if not (0 <= start_row < n and 0 <= start_col < n):
        raise ValueError("pos must be a square on the board")

    squares = n * n
    possible_squares = [[] for _ in range(squares)]

    for row in range(n):
        for col in range(n):
            origin = row * n + col
            for row_move, col_move in POSSIBLE_MOVES:
                new_row = row + row_move
                new_col = col + col_move
                if 0 <= new_row < n and 0 <= new_col < n:
                    landing = new_row * n + new_col
                    possible_squares[origin].append(landing)

    starting_square = start_row * n + start_col
    route = [starting_square]
    visited = {starting_square}

    def free_moves(square):
        unused_exits = 0
        for landing in possible_squares[square]:
            if landing not in visited:
                unused_exits += 1
        return unused_exits

    def search(current):
        if len(route) == squares:
            return True

        candidates = []
        
        for landing in possible_squares[current]:
            if landing not in visited:
                candidates.append(landing)

        candidates.sort(key=free_moves)

        for landing in candidates:
            route.append(landing)
            visited.add(landing)

            if search(landing):
                return True

            route.pop()
            visited.remove(landing)

        return False

    if not search(starting_square):
        return []

    return [(square // n, square % n) for square in route]
