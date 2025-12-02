"""
Unit tests for typing_test.py using unittest framework.
Tests all data structures, algorithms, and classes.
"""

import unittest
import time
from typing_test import (
    Queue, MinHeap, TypingStats, TextManager, 
    WordDictionary, merge_sort, TypingTest
)


class TestQueue(unittest.TestCase):
    """Test cases for Queue data structure."""
    
    def test_queue_operations(self):
        """Test basic queue operations."""
        q = Queue()
        self.assertTrue(q.is_empty())
        self.assertEqual(q.size(), 0)
        
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        
        self.assertFalse(q.is_empty())
        self.assertEqual(q.size(), 3)
        self.assertEqual(q.peek(), 1)
        
        self.assertEqual(q.dequeue(), 1)
        self.assertEqual(q.dequeue(), 2)
        self.assertEqual(q.size(), 1)
        
        self.assertEqual(q.dequeue(), 3)
        self.assertTrue(q.is_empty())
        self.assertIsNone(q.dequeue())


class TestMinHeap(unittest.TestCase):
    """Test cases for MinHeap data structure."""
    
    def test_heap_operations(self):
        """Test basic heap operations."""
        h = MinHeap()
        self.assertTrue(h.is_empty())
        
        h.push(5)
        h.push(2)
        h.push(8)
        h.push(1)
        
        self.assertFalse(h.is_empty())
        self.assertEqual(h.size(), 4)
        self.assertEqual(h.peek(), 1)
        
        self.assertEqual(h.pop(), 1)
        self.assertEqual(h.pop(), 2)
        self.assertEqual(h.pop(), 5)
        self.assertEqual(h.pop(), 8)
        self.assertTrue(h.is_empty())


class TestTypingStats(unittest.TestCase):
    """Test cases for TypingStats class."""
    
    def test_stats_tracking(self):
        """Test statistics tracking."""
        stats = TypingStats()
        
        stats.start()
        time.sleep(0.1)
        
        stats.record_char(True)
        stats.record_char(True)
        stats.record_char(False)
        
        stats.stop()
        
        result = stats.get_stats()
        self.assertEqual(result['total_chars'], 3)
        self.assertEqual(result['correct_chars'], 2)
        self.assertEqual(result['incorrect_chars'], 1)
        self.assertGreater(result['elapsed_time'], 0)
    
    def test_wpm_calculation(self):
        """Test WPM calculation."""
        stats = TypingStats()
        stats.start()
        
        # Type 25 correct characters (5 words) in 1 second = 300 WPM
        for _ in range(25):
            stats.record_char(True)
        
        time.sleep(1.0)
        stats.stop()
        
        wpm = stats.calculate_wpm()
        self.assertGreater(wpm, 0)
    
    def test_accuracy_calculation(self):
        """Test accuracy calculation."""
        stats = TypingStats()
        
        stats.record_char(True)
        stats.record_char(True)
        stats.record_char(False)
        stats.record_char(True)
        
        accuracy = stats.calculate_accuracy()
        self.assertEqual(accuracy, 75.0)


class TestTextManager(unittest.TestCase):
    """Test cases for TextManager class."""
    
    def test_text_processing(self):
        """Test text processing."""
        text = "hello world"
        manager = TextManager(text)
        
        self.assertEqual(manager.get_current_word(), "hello")
        self.assertEqual(manager.get_remaining_text(), "hello world")
        
        # Process "hello"
        for char in "hello":
            manager.process_char(char)
        
        self.assertEqual(manager.get_current_word(), "world")
        
        # Process "world"
        for char in "world":
            manager.process_char(char)
        
        self.assertTrue(manager.is_complete())
    
    def test_char_accuracy(self):
        """Test character accuracy checking."""
        text = "test"
        manager = TextManager(text)
        
        self.assertTrue(manager.process_char('t'))
        self.assertTrue(manager.process_char('e'))
        self.assertFalse(manager.process_char('x'))  # Wrong character
        self.assertTrue(manager.process_char('s'))
        self.assertTrue(manager.process_char('t'))


class TestWordDictionary(unittest.TestCase):
    """Test cases for WordDictionary and Binary Search."""
    
    def test_binary_search(self):
        """Test binary search algorithm."""
        words = ["apple", "banana", "cherry", "date", "elderberry"]
        word_dict = WordDictionary(words)
        
        self.assertTrue(word_dict.binary_search("apple"))
        self.assertTrue(word_dict.binary_search("cherry"))
        self.assertTrue(word_dict.binary_search("elderberry"))
        self.assertFalse(word_dict.binary_search("grape"))
        self.assertFalse(word_dict.binary_search("zebra"))
    
    def test_binary_search_empty(self):
        """Test binary search on empty dictionary."""
        word_dict = WordDictionary([])
        self.assertFalse(word_dict.binary_search("test"))


class TestMergeSort(unittest.TestCase):
    """Test cases for Merge Sort algorithm."""
    
    def test_merge_sort(self):
        """Test merge sort algorithm."""
        # List of tuples: (WPM, name)
        results = [(45, "Alice"), (60, "Bob"), (30, "Charlie"), (75, "David")]
        sorted_results = merge_sort(results)
        
        # Should be sorted by WPM in descending order
        self.assertEqual(sorted_results[0][0], 75)
        self.assertEqual(sorted_results[1][0], 60)
        self.assertEqual(sorted_results[2][0], 45)
        self.assertEqual(sorted_results[3][0], 30)
    
    def test_merge_sort_empty(self):
        """Test merge sort on empty list."""
        self.assertEqual(merge_sort([]), [])
    
    def test_merge_sort_single(self):
        """Test merge sort on single element."""
        self.assertEqual(merge_sort([(50, "Test")]), [(50, "Test")])


class TestTypingTest(unittest.TestCase):
    """Test cases for TypingTest main class."""
    
    def test_test_initialization(self):
        """Test test initialization."""
        test = TypingTest(test_duration=30)
        self.assertFalse(test.is_active())
        self.assertEqual(test.get_current_text(), "")
    
    def test_start_test(self):
        """Test starting a test."""
        test = TypingTest(test_duration=30)
        text = test.start_test("hello world")
        
        self.assertTrue(test.is_active())
        self.assertEqual(test.get_current_text(), "hello world")
        self.assertEqual(text, "hello world")
    
    def test_process_input(self):
        """Test processing user input."""
        test = TypingTest(test_duration=30)
        test.start_test("test")
        
        status = test.process_input("t")
        self.assertIn('wpm', status)
        self.assertIn('accuracy', status)
        self.assertIn('time_remaining', status)
        self.assertTrue(status['is_active'])
    
    def test_end_test(self):
        """Test ending a test."""
        test = TypingTest(test_duration=30)
        test.start_test("test")
        test.end_test()
        
        self.assertFalse(test.is_active())
        results = test.get_final_results()
        self.assertIn('wpm', results)
        self.assertIn('accuracy', results)


class TestIntegration(unittest.TestCase):
    """Integration tests combining multiple components."""
    
    def test_full_typing_flow(self):
        """Test complete typing test flow."""
        test = TypingTest(test_duration=5)
        text = test.start_test("quick brown fox")
        
        # Simulate typing
        user_input = "quick brown fox"
        status = test.process_input(user_input)
        
        test.end_test()
        results = test.get_final_results()
        
        self.assertGreater(results['total_chars'], 0)
        self.assertGreaterEqual(results['accuracy'], 0)
        self.assertGreaterEqual(results['wpm'], 0)
    
    def test_data_structures_work_together(self):
        """Test that all data structures work together."""
        # Queue
        q = Queue()
        q.enqueue("word1")
        q.enqueue("word2")
        
        # Heap
        h = MinHeap()
        h.push(5)
        h.push(3)
        
        # Dictionary
        word_dict = WordDictionary(["word1", "word2"])
        
        # Integration
        word = q.dequeue()
        self.assertTrue(word_dict.binary_search(word))
        
        priority = h.pop()
        self.assertEqual(priority, 3)


if __name__ == '__main__':
    unittest.main()

