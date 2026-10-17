# Start of a Trie class
# The logic of the trie is that a node is the result of
# stepping through a string character by character. When you
# reach the end of the string, you will be at the node pointed to
# by the last character. _is_word tells you if that is the end
# of a word.
#
# The root is entirely consistent with this rule, as it is
# the node you reach having stepped through no characters.
# Its _children contains pointers to sub-tries corresponding
# to the starting letters in the string.

class Trie:

    # Add any attributes you want/need.
    # Any arguments you add to __init__() must follow the ones
    # defined below and have a default value.

    def __init__(self, is_word = False):
        self._is_word = is_word
        self._children = {} # children are a dictionary
    
    def _follow(self, text, keep_path=False):
        current = self
        route = []

        for letter in text:
            if letter not in current._children:
                return (None, route) if keep_path else None

            route.append((current, letter))
            current = current._children[letter]

        return (current, route) if keep_path else current

    def add(self, key):
        self._check_key(key)
        current = self

        for letter in key:
            current = current._children.setdefault(letter, Trie())

        if current._is_word:
            return False

        current._is_word = True
        return True

    def add_keys(self, tuple_of_keys):
        added = 0

        for key in tuple_of_keys:
            added += self.add(key)

        return added

    def remove(self, key):
        self._check_key(key)
        node, route = self._follow(key, keep_path=True)

        if node is None or not node._is_word:
            return False

        node._is_word = False

        for parent, letter in reversed(route):
            child = parent._children[letter]

            if child._is_word or child._children:
                break

            del parent._children[letter]

        return True

    def __contains__(self, key):
        self._check_key(key)
        node = self._follow(key)
        return node is not None and node._is_word

    def partial(self, prefix):
        if prefix is None:
            return []

        start = self._follow(prefix)

        if start is None:
            return []

        matches = []
        pending = [(start, prefix)]

        while pending:
            node, word = pending.pop()

            if node._is_word:
                matches.append(word)

            for letter, child in reversed(
                list(node._children.items())
            ):
                pending.append((child, word + letter))

        return matches

    @staticmethod
    def _check_key(key):
        if key is None or key == "":
            raise ValueError("Invalid key")
