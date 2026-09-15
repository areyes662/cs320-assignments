# Class that implements binary tree with features to support
# a heap
from collections.abc import Container


class BinaryTreeWeighted(Container):
    __emptyflag = object()
    strict_checking = (
        False  # Set to True for richer sanity checking
    )

    def __init__(self, value=__emptyflag, parent=None):
        self.value = value
        self.parent = parent
        self.weight = 1
        self.left = None
        self.right = None

    # Makes it possible to say btw[i] to access level i in tree btw
    # Note we carefully don't define __len__, so the tree is NOT iterable
    # And not a Collection
    def __getitem__(self, key):
        try:
            if key < 0:
                raise ValueError(
                    "key must be positive integer"
                )
        except ValueError:
            raise
        except Exception:
            raise TypeError(f"invalid key ({key})")

        return self.__level(key)

    # Most trees don't support x in tree, but we do as it is
    # useful for debugging
    # Warning, if tree has loops (e.g. a leaf that points to root)
    # this will fail with an excess recursion error
    def __contains__(self, value):
        self.__valid_key(value)

        if self.value == value:
            return True

        if self.left and value in self.left:
            return True

        if self.right and value in self.right:
            return True

        return False

    # Prints entire subtree rooted by self
    # For just self, use repr()
    def __str__(self):
        level = 0
        tree_by_levels = []

        while new_level := self[level]:
            tree_by_levels += new_level
            level += 1

        return f"{tree_by_levels}"

    # Prints the values and weights of self, parent, left, and right nodes,
    # in that order
    # This method is SLOW and str() also uses this method to build your tree
    # Your solution should NOT use either, these are just to help visualize
    def __repr__(self):
        right_value = left_value = parent_value = self_value = "*"
        right_weight = left_weight = parent_weight = self_weight = "*"

        if self.right:
            right_value = self.right.value
            right_weight = self.right.weight

        if self.left:
            left_value = self.left.value
            left_weight = self.left.weight

        if self.parent:
            parent_value = self.parent.value
            parent_weight = self.parent.weight

        if not self.is_empty():
            self_value = self.value
            self_weight = self.weight

        return (
            f"S:({self_value},{self_weight}) P:({parent_value},{parent_weight}) "
            + f"L:({left_value},{left_weight}) R:({right_value},{right_weight})"
        )

    # Check that node's value can be compared nodes already in the
    # Tree (we just do a comparison -- this means we can store any
    # Comparable (strings, numbers, etc) but all keys in a given tree
    # Are compatible)
    def __valid_key(self, key):
        if self.strict_checking:
            try:
                if key < self.value:  # confirm can compare
                    pass
            except Exception:
                raise (
                    ValueError,
                    "key must match type of existing tree values",
                )

    def __valid_child(self, btnode):
        self.__valid_key(btnode.value)

        if self.strict_checking and btnode.parent:
            raise (
                ValueError,
                "node to be added already has parent",
            )

    # Return a list of nodes at a given level
    def __level(self, key):
        if key == 0:
            return [repr(self)]

        rside = []
        lside = []

        if self.right:
            rside = self.right.__level(key - 1)

        if self.left:
            lside = self.left.__level(key - 1)

        return lside + rside

    def add_right(self, btnode):
        self.__valid_child(btnode)

        if self.strict_checking and self.right:
            raise ValueError("node already has a right child")

        self.right = btnode
        btnode.parent = self

        return self

    def add_left(self, btnode):
        self.__valid_child(btnode)

        if self.strict_checking and self.left:
            raise ValueError("node already has a left child")

        self.left = btnode
        btnode.parent = self

        return self

    def is_empty(self):
        if self.value == BinaryTreeWeighted.__emptyflag:
            return True
        else:
            return False

    def make_empty(self):
        self.value = BinaryTreeWeighted.__emptyflag
    
    
# End of BinaryTreeWeighted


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
    # Insert value into the min heap rooted at h
    if h.is_empty():
        h.value = value
        h.weight = 1
        return

    try:
        value < h.value
    except Exception as error:
        raise ValueError(
            "Inserted value must be comparable with existing values"
        ) from error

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


def restore_after_extract(node):
    # Move the value downward until heap order is restored
    while node.left is not None:
        child = node.left

        if node.right is not None and node.right.value < child.value:
            child = node.right

        if node.value <= child.value:
            return

        node.value, child.value = child.value, node.value
        node = child


def extract(h):
    # Remove and return the smallest value in the min heap
    if h.is_empty():
        raise ValueError("Cannot extract from an empty heap")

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

    restore_after_extract(h)

    return minimum

