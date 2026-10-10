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

    def __init__(self, is_word):
        self._is_word = is_word
        self._children = {} # children are a dictionary