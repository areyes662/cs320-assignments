def p2p(root, position):
    # Return the nodes encountered while traveling to a position in the tree
    current = root
    traveled = [root]

    for direction in bin(position)[3:]:
        if direction == "0":
            current = current.left
        else:
            current = current.right

        traveled.append(current)

    return traveled