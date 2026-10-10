
import unittest
from solution import Trie


class TestTrie(unittest.TestCase):

    def setUp(self):
        self.trie = Trie()

    # Tests the add() method
    def test_add_new_word(self):
        self.assertTrue(self.trie.add("fork"))
        self.assertIn("fork", self.trie)

    def test_add_duplicate_word(self):
        self.trie.add("fork")
        self.assertFalse(self.trie.add("fork"))

    def test_add_prefix_as_word(self):
        self.trie.add("fork")
        self.assertTrue(self.trie.add("for"))
        self.assertIn("for", self.trie)

    def test_add_invalid_keys(self):
        for key in (None, ""):
            with self.assertRaises(ValueError):
                self.trie.add(key)

    def test_add_unicode_word(self):
        self.assertTrue(self.trie.add("café"))
        self.assertIn("café", self.trie)
