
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

    # Tests remove()
    def test_remove_existing_word(self):
        self.trie.add("fork")
        self.assertTrue(self.trie.remove("fork"))
        self.assertNotIn("fork", self.trie)

    def test_remove_missing_word(self):
        self.assertFalse(self.trie.remove("fork"))

    def test_remove_word_keep_children(self):
        self.trie.add_keys(("for", "fork", "form"))
        self.assertTrue(self.trie.remove("for"))
        self.assertNotIn("for", self.trie)
        self.assertIn("fork", self.trie)
        self.assertIn("form", self.trie)

    def test_remove_word_keep_prefix(self):
        self.trie.add_keys(("for", "fork"))
        self.assertTrue(self.trie.remove("fork"))
        self.assertIn("for", self.trie)

    def test_remove_same_word_twice(self):
        self.trie.add("fork")
        self.assertTrue(self.trie.remove("fork"))
        self.assertFalse(self.trie.remove("fork"))

    def test_remove_invalid_keys(self):
        for key in (None, ""):
            with self.assertRaises(ValueError):
                self.trie.remove(key)

    # Tests __contains__()
    def test_contains_existing_word(self):
        self.trie.add("fork")
        self.assertTrue("fork" in self.trie)

    def test_contains_missing_word(self):
        self.assertFalse("fork" in self.trie)

    def test_contains_prefix_not_word(self):
        self.trie.add("fork")
        self.assertFalse("for" in self.trie)

    def test_contains_invalid_keys(self):
        for key in (None, ""):
            with self.assertRaises(ValueError):
                self.trie.__contains__(key)


