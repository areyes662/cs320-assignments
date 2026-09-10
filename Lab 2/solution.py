def path(root, position):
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

def restore_after_insert(current_node):
    while current_node.parent is not None:
        parent_node = current_node.parent

        current_value = current_node.value
        parent_value = parent_node.value

        if current_value >= parent_value:
            break

        temporary_value = current_node.value
        current_node.value = parent_node.value
        parent_node.value = temporary_value

        current_node = parent_node