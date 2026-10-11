
import unittest
from solution import Trie


class TestTrie(unittest.TestCase):

    def setUp(self):
        self.trie = Trie()

    # Tests add()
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
  
    # Tests add_keys()
    def test_add_keys_multiple_words(self):
        words = ("fork", "form", "forget")
        self.assertEqual(self.trie.add_keys(words), 3)

    def test_add_keys_with_duplicates(self):
        words = ("fork", "form", "fork")
        self.assertEqual(self.trie.add_keys(words), 2)

    def test_add_keys_existing_words(self):
        self.trie.add("fork")
        words = ("fork", "form", "forget")
        self.assertEqual(self.trie.add_keys(words), 2)

    def test_add_keys_empty_tuple(self):
        self.assertEqual(self.trie.add_keys(()), 0)

    def test_add_keys_invalid_key(self):
        with self.assertRaises(ValueError):
            self.trie.add_keys(("fork", None))
