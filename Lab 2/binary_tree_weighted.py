from collections.abc import Container


class BinaryTreeWeighted(Container):
    __emptyflag = object()
    strict_checking = False

    def __init__(self, value=__emptyflag, parent=None):
        self.value = value
        self.parent = parent
        self.weight = 1
        self.left = None
        self.right = None

    def __getitem__(self, key):
        try:
            if key < 0:
                raise ValueError("key must be a positive integer")
        except ValueError:
            raise
        except Exception:
            raise TypeError(f"invalid key ({key})")

        return self._level(key)

    def __contains__(self, value):
        if self.is_empty():
            return False

        self._valid_key(value)

        if self.value == value:
            return True

        if self.left is not None and value in self.left:
            return True

        if self.right is not None and value in self.right:
            return True

        return False

    def __str__(self):
        level = 0
        tree_by_levels = []

        while True:
            new_level = self[level]

            if not new_level:
                break

            tree_by_levels += new_level
            level += 1

        return f"{tree_by_levels}"

    def __repr__(self):
        self_value = "*"
        self_weight = "*"
        parent_value = "*"
        parent_weight = "*"
        left_value = "*"
        left_weight = "*"
        right_value = "*"
        right_weight = "*"

        if self.right is not None:
            right_value = self.right.value
            right_weight = self.right.weight

        if self.left is not None:
            left_value = self.left.value
            left_weight = self.left.weight

        if self.parent is not None:
            parent_value = self.parent.value
            parent_weight = self.parent.weight

        if not self.is_empty():
            self_value = self.value
            self_weight = self.weight

        return (
            f"S:({self_value},{self_weight}) "
            f"P:({parent_value},{parent_weight}) "
            f"L:({left_value},{left_weight}) "
            f"R:({right_value},{right_weight})"
        )

    def _valid_key(self, key):
        if self.strict_checking:
            try:
                if key < self.value:
                    pass
            except Exception:
                raise ValueError(
                    "key must match type of existing tree values"
                )

    def _valid_child(self, node):
        if not isinstance(node, BinaryTreeWeighted):
            raise TypeError("child must be a BinaryTreeWeighted node")

        if not node.is_empty():
            self._valid_key(node.value)

        if self.strict_checking and node.parent is not None:
            raise ValueError("node to be added already has a parent")

    def _level(self, key):
        if key == 0:
            if self.is_empty():
                return []
            return [repr(self)]

        nodes = []

        if self.left is not None:
            nodes += self.left._level(key - 1)

        if self.right is not None:
            nodes += self.right._level(key - 1)

        return nodes

    def add_right(self, node):
        self._valid_child(node)

        if self.strict_checking and self.right is not None:
            raise ValueError("node already has a right child")

        self.right = node
        node.parent = self

        return self

    def add_left(self, node):
        self._valid_child(node)

        if self.strict_checking and self.left is not None:
            raise ValueError("node already has a left child")

        self.left = node
        node.parent = self

        return self

    def is_empty(self):
        return self.value is BinaryTreeWeighted.__emptyflag

    def make_empty(self):
        self.value = BinaryTreeWeighted.__emptyflag