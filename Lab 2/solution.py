from binary_tree_weighted import BinaryTreeWeighted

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
    # Move a newly inserted value upward until heap order is restored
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

def insert(h, value):
    #Insert value into the min heap rooted at h
    if h.is_empty():
        h.value = value
        h.weight = 1
        return

    next_position = h.weight + 1
    parent_path = path(h, next_position // 2)
    parent = parent_path[-1]

    new_node = BinaryTreeWeighted(value)

    if parent.left is None:
        parent.add_left(new_node)
    else:
        parent.add_right(new_node)

    for node in parent_path:
        node.weight += 1

    restore_after_insert(new_node)

def _restore_after_extract(node):
    #Move the value downward until heap order is restored
    while node.left is not None:
        child = node.left

        if node.right is not None and node.right.value < child.value:
            child = node.right

        if node.value <= child.value:
            return

        node.value, child.value = child.value, node.value
        node = child

def extract(h):
    #Remove and return the smallest value in the min heap
    if h.is_empty():
        raise IndexError("Cannot extract from an empty heap")

    minimum = h.value

    if h.weight == 1:
        h.make_empty()
        return minimum

    last_path = path(h, h.weight)
    last = last_path[-1]
    parent = last.parent

    h.value = last.value

    if parent.left is last:
        parent.left = None
    else:
        parent.right = None

    for node in last_path[:-1]:
        node.weight -= 1

    _restore_after_extract(h)

    return minimum