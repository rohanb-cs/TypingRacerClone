"""
MonkeyType Clone - Typing Speed Test
CS313E Project Implementation

This module implements a typing speed test application using various
data structures and algorithms learned in CS313E.
"""

import time
import heapq
from collections import deque
from typing import List, Dict, Tuple
import random


class Queue:
    """
    Queue data structure implementation using deque.
    Used for managing text chunks in FIFO order.
    """
    
    def __init__(self):
        self._items = deque()
        
    
    def enqueue(self, item):
        """Add item to the rear of the queue."""
        self._items.append(item)
    
    def dequeue(self):
        """Remove and return item from the front of the queue."""
        if self.is_empty():
            return None
        return self._items.popleft()
    
    def is_empty(self):
        """Check if queue is empty."""
        return len(self._items) == 0
    
    def size(self):
        """Return the size of the queue."""
        return len(self._items)
    
    def peek(self):
        """Return the front item without removing it."""
        if self.is_empty():
            return None
        return self._items[0]


class MinHeap:
    """
    Min-Heap implementation using heapq.
    Used for priority queue operations to manage word difficulty.
    """
    
    def __init__(self):
        self._heap = []
    
    def push(self, item):
        """Add item to the heap."""
        heapq.heappush(self._heap, item)
    
    def pop(self):
        """Remove and return the smallest item."""
        if self.is_empty():
            return None
        return heapq.heappop(self._heap)
    
    def is_empty(self):
        """Check if heap is empty."""
        return len(self._heap) == 0
    
    def size(self):
        """Return the size of the heap."""
        return len(self._heap)
    
    def peek(self):
        """Return the smallest item without removing it."""
        if self.is_empty():
            return None
        return self._heap[0]


class TypingStats:
    """
    Class to track typing statistics using Dictionary data structure.
    Implements encapsulation with private attributes.
    """
    
    def __init__(self):
        self._stats = {
            'total_chars': 0,
            'correct_chars': 0,
            'incorrect_chars': 0,
            'start_time': None,
            'end_time': None,
            'words_typed': []
        }
    
    def record_char(self, is_correct: bool):
        """Record a character input."""
        self._stats['total_chars'] += 1
        if is_correct:
            self._stats['correct_chars'] += 1
        else:
            self._stats['incorrect_chars'] += 1
    
    def record_word(self, word: str, is_correct: bool):
        """Record a completed word."""
        self._stats['words_typed'].append((word, is_correct))
    
    def start(self):
        """Start the timer."""
        self._stats['start_time'] = time.time()
    
    def stop(self):
        """Stop the timer."""
        self._stats['end_time'] = time.time()
    
    def get_elapsed_time(self) -> float:
        """Get elapsed time in seconds."""
        if not self._stats['start_time']:
            return 0.0
        end = self._stats['end_time'] or time.time()
        return end - self._stats['start_time']
    
    def calculate_wpm(self) -> float:
        """
        Calculate words per minute.
        WPM = (correct characters / 5) / minutes taken
        """
        time_minutes = self.get_elapsed_time() / 60.0
        if time_minutes == 0:
            return 0.0
        # WPM = (correct characters / 5) / minutes
        words_typed = self._stats['correct_chars'] / 5.0
        return words_typed / time_minutes
    
    def calculate_raw_wpm(self) -> float:
        """
        Calculate raw words per minute.
        Raw WPM = (total characters / 5) / minutes taken
        """
        time_minutes = self.get_elapsed_time() / 60.0
        if time_minutes == 0:
            return 0.0
        # Raw WPM = (total characters / 5) / minutes
        words_typed = self._stats['total_chars'] / 5.0
        return words_typed / time_minutes
    
    def calculate_accuracy(self) -> float:
        """
        Calculate accuracy percentage.
        Accuracy = (correct characters / total characters) * 100
        """
        if self._stats['total_chars'] == 0:
            return 0.0
        return (self._stats['correct_chars'] / self._stats['total_chars']) * 100.0
    
    def get_stats(self) -> Dict:
        """Get all statistics (public method for accessing private data)."""
        return {
            'wpm': self.calculate_wpm(),
            'raw_wpm': self.calculate_raw_wpm(),
            'accuracy': self.calculate_accuracy(),
            'total_chars': self._stats['total_chars'],
            'correct_chars': self._stats['correct_chars'],
            'incorrect_chars': self._stats['incorrect_chars'],
            'elapsed_time': self.get_elapsed_time()
        }


class TextManager:
    """
    Manages text for typing test using Queue data structure.
    """
    
    def __init__(self, text: str):
        self._text = text
        self._words = text.split()
        self._word_queue = Queue()
        self._current_word_index = 0
        self._current_char_index = 0
        
        # Initialize queue with words
        for word in self._words:
            self._word_queue.enqueue(word)
    
    def get_current_word(self) -> str:
        """Get the current word being typed."""
        if self._current_word_index < len(self._words):
            return self._words[self._current_word_index]
        return ""
    
    def get_remaining_text(self) -> str:
        """Get remaining text to type."""
        remaining_words = self._words[self._current_word_index:]
        return " ".join(remaining_words)
    
    def process_char(self, char: str) -> bool:
        """
        Process a typed character.
        Returns True if correct, False otherwise.
        Only advances position if character is correct.
        """
        current_word = self.get_current_word()
        if not current_word:
            return False
        
        if self._current_char_index < len(current_word):
            expected_char = current_word[self._current_char_index]
            is_correct = char == expected_char
            
            # Only advance if correct
            if is_correct:
                self._current_char_index += 1
                
                # Check if word is complete
                if self._current_char_index >= len(current_word):
                    self._current_word_index += 1
                    self._current_char_index = 0
                    if not self._word_queue.is_empty():
                        self._word_queue.dequeue()
            
            return is_correct
        return False
    
    def is_complete(self) -> bool:
        """Check if all text has been typed."""
        return self._current_word_index >= len(self._words)
    
    def get_progress(self) -> float:
        """Get typing progress as percentage."""
        if not self._words:
            return 0.0
        return (self._current_word_index / len(self._words)) * 100.0


class WordDictionary:
    """
    Dictionary-based word storage with Binary Search for word lookup.
    """
    
    def __init__(self, words: List[str]):
        # Sort words for binary search
        self._words = sorted(words)
    
    def binary_search(self, word: str) -> bool:
        """
        Binary Search algorithm to check if word exists in dictionary.
        """
        left, right = 0, len(self._words) - 1
        
        while left <= right:
            mid = (left + right) // 2
            if self._words[mid] == word:
                return True
            elif self._words[mid] < word:
                left = mid + 1
            else:
                right = mid - 1
        
        return False
    
    def get_words(self) -> List[str]:
        """Get all words in the dictionary."""
        return self._words.copy()


def merge_sort(arr: List[Tuple]) -> List[Tuple]:
    """
    Merge Sort algorithm (Divide and Conquer) for sorting results.
    Sorts by WPM in descending order.
    """
    if len(arr) <= 1:
        return arr
    
    # Divide
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    # Conquer and Merge
    return merge(left, right)


def merge(left: List[Tuple], right: List[Tuple]) -> List[Tuple]:
    """Merge two sorted lists."""
    result = []
    i, j = 0, 0
    
    while i < len(left) and j < len(right):
        # Compare by WPM (first element of tuple)
        if left[i][0] >= right[j][0]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result


class TypingTest:
    """
    Main typing test class implementing OOP principles.
    Uses encapsulation, abstraction, and polymorphism.
    """
    
    # Class variable for sample texts
    SAMPLE_TEXTS = [
        "The quick brown fox jumps over the lazy dog. Programming is an art that requires patience and practice.",
        "Data structures and algorithms form the foundation of computer science. Understanding them is crucial for any developer.",
        "JavaScript is a versatile language used for web development. It allows developers to create interactive and dynamic websites.",
        "Practice makes perfect when it comes to typing. Consistent practice will improve your speed and accuracy over time.",
        "Computer science involves problem solving and logical thinking. Algorithms help us solve complex problems efficiently.",
        "Python is a powerful programming language known for its simplicity and readability. Many developers prefer it for rapid development.",
        "The internet has revolutionized how we communicate and access information. It connects billions of people around the world.",
        "Machine learning and artificial intelligence are transforming industries. These technologies enable computers to learn from data.",
        "Software engineering requires careful planning and design. Good code is not just functional but also maintainable and scalable.",
        "Open source software has changed the technology landscape. Collaboration and sharing knowledge benefits everyone in the community.",
        "Cloud computing allows businesses to scale their infrastructure dynamically. It provides flexibility and cost efficiency.",
        "Cybersecurity is increasingly important in our digital world. Protecting data and systems requires constant vigilance and updates.",
        "Mobile applications have become essential tools in daily life. They provide convenience and connectivity on the go.",
        "Database systems store and manage vast amounts of information. They are crucial for modern applications and services.",
        "User experience design focuses on creating intuitive interfaces. Good design makes technology accessible to everyone."
    ]
    
    def __init__(self, test_duration: int = 15):
        """
        Constructor for TypingTest.
        
        Args:
            test_duration: Duration of test in seconds (default: 30)
        """
        self._test_duration = test_duration
        self._text_manager = None
        self._stats = None
        self._word_dict = None
        self._is_active = False
        self._start_time = None
        self._last_processed_length = 0  # Track how many characters have been processed
    
    def start_test(self, text: str = None):
        """
        Start a new typing test.
        
        Args:
            text: Optional custom text. If None, random text is selected.
        """
        if text is None:
            text = random.choice(self.SAMPLE_TEXTS)
        
        self._text_manager = TextManager(text)
        self._stats = TypingStats()
        
        # Create word dictionary for binary search
        words = text.split()
        self._word_dict = WordDictionary(words)
        
        self._is_active = True
        self._stats.start()
        self._start_time = time.time()
        self._last_processed_length = 0  # Reset processed length counter
        
        return text
    
    def process_input(self, user_input: str) -> Dict:
        """
        Process user input and return current status.
        Auto-ends when all text is typed.
        
        Args:
            user_input: The text typed by the user
            
        Returns:
            Dictionary with current status information
        """
        if not self._is_active or not self._text_manager:
            return {}
        
        # Process each character
        expected_text = self._text_manager._text
        
        # Check if text is complete (all correct characters typed)
        if len(user_input) >= len(expected_text):
            # All characters typed, end the test
            self.end_test()
            return {
                'time_remaining': 0,
                'wpm': round(self._stats.calculate_wpm(), 1),
                'raw_wpm': round(self._stats.calculate_raw_wpm(), 1),
                'accuracy': round(self._stats.calculate_accuracy(), 2),
                'progress': 100.0,
                'is_complete': True,
                'is_active': False
            }
        
        # Check if time is up
        elapsed = time.time() - self._start_time
        time_remaining = max(0, self._test_duration - elapsed)
        
        if time_remaining <= 0:
            self.end_test()
        
        return {
            'time_remaining': time_remaining,
            'wpm': round(self._stats.calculate_wpm(), 1),
            'raw_wpm': round(self._stats.calculate_raw_wpm(), 1),
            'accuracy': round(self._stats.calculate_accuracy(), 2),
            'progress': self._text_manager.get_progress(),
            'is_complete': self._text_manager.is_complete(),
            'is_active': self._is_active
        }
    
    def end_test(self):
        """End the typing test."""
        if not self._is_active:
            return
        
        self._is_active = False
        self._stats.stop()
    
    def get_final_results(self) -> Dict:
        """
        Get final test results.
        
        Returns:
            Dictionary with final statistics
        """
        if self._stats:
            return self._stats.get_stats()
        return {}
    
    def is_active(self) -> bool:
        """Check if test is currently active."""
        return self._is_active
    
    def get_current_text(self) -> str:
        """Get the current text being typed."""
        if self._text_manager:
            return self._text_manager._text
        return ""


def main():
    """
    Main function to run the typing test in console mode.
    """
    print("=" * 60)
    print("MonkeyType Clone - Typing Speed Test")
    print("=" * 60)
    print()
    
    test = TypingTest(test_duration=30)
    text = test.start_test()
    
    print(f"Text to type:")
    print(f"{text}\n")
    print("Start typing! (30 seconds)")
    print("Press Enter when done or wait for timer to expire.\n")
    print("-" * 60)
    
    user_input = ""
    start_time = time.time()
    
    try:
        while test.is_active():
            elapsed = time.time() - start_time
            time_remaining = max(0, 30 - elapsed)
            
            if time_remaining <= 0:
                break
            
            # Non-blocking input simulation (simplified for console)
            # In a real GUI, this would be event-driven
            char = input() if time_remaining > 0 else ""
            if char:
                user_input += char
                status = test.process_input(user_input)
                
                if status:
                    print(f"\rTime: {status['time_remaining']:.1f}s | "
                          f"WPM: {status['wpm']} | "
                          f"Accuracy: {status['accuracy']:.1f}%", end="", flush=True)
    except KeyboardInterrupt:
        pass
    
    test.end_test()
    results = test.get_final_results()
    
    print("\n" + "=" * 60)
    print("Test Complete!")
    print("=" * 60)
    print(f"WPM: {results['wpm']}")
    print(f"Accuracy: {results['accuracy']:.2f}%")
    print(f"Total Characters: {results['total_chars']}")
    print(f"Correct Characters: {results['correct_chars']}")
    print(f"Incorrect Characters: {results['incorrect_chars']}")
    print(f"Time Elapsed: {results['elapsed_time']:.2f} seconds")
    print("=" * 60)


if __name__ == "__main__":
    main()

