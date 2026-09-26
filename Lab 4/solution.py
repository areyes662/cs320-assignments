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
