# MonkeyType Clone - Typing Speed Test

## Project Description

This project implements a simple typing speed test application (MonkeyType clone) using Python, data structures, and algorithms learned in CS313E. The application allows users to type a given text for 30 seconds and tracks their words per minute (WPM) and accuracy.

## Project Components

### 1. Data Structures Used

1. **Queue** (Implemented using `deque`)
   - Used for managing text chunks in FIFO order
   - Located in `TextManager` class for word processing

2. **Min-Heap** (Implemented using `heapq`)
   - Used for priority queue operations
   - Can be extended for managing word difficulty levels

3. **Dictionary** (Python `dict`)
   - Used in `TypingStats` class for tracking statistics
   - Stores character counts, timing information, and word records

4. **Arrays/Lists** (Python `list`)
   - Used throughout for storing words, characters, and results
   - Used in `WordDictionary` for binary search

### 2. Algorithms Used

1. **Binary Search**
   - Implemented in `WordDictionary.binary_search()`
   - Used for efficient word lookup in sorted dictionary
   - Time complexity: O(log n)

2. **Merge Sort** (Divide and Conquer)
   - Implemented in `merge_sort()` function
   - Used for sorting test results by WPM
   - Time complexity: O(n log n)
   - Demonstrates divide and conquer strategy

### 3. Classes and OOP Concepts

1. **Queue Class**
   - Encapsulation: Private `_items` attribute
   - Methods: `enqueue()`, `dequeue()`, `is_empty()`, `size()`, `peek()`

2. **MinHeap Class**
   - Encapsulation: Private `_heap` attribute
   - Methods: `push()`, `pop()`, `is_empty()`, `size()`, `peek()`

3. **TypingStats Class**
   - Encapsulation: Private `_stats` dictionary
   - Public methods for accessing statistics
   - Methods: `record_char()`, `calculate_wpm()`, `calculate_accuracy()`, `get_stats()`

4. **TextManager Class**
   - Encapsulation: Private attributes for text management
   - Uses Queue internally for word management
   - Methods: `get_current_word()`, `process_char()`, `is_complete()`

5. **WordDictionary Class**
   - Encapsulation: Private `_words` list
   - Implements Binary Search algorithm
   - Methods: `binary_search()`, `get_words()`

6. **TypingTest Class** (Main Class)
   - Encapsulation: Private attributes for test state
   - Abstraction: High-level interface for typing test
   - Constructor: Initializes test with duration
   - Methods: `start_test()`, `process_input()`, `end_test()`, `get_final_results()`

### 4. Libraries Used

**Built-in Python Libraries:**
- `time`: For timing operations
- `heapq`: For heap operations
- `collections.deque`: For efficient queue operations
- `typing`: For type hints
- `random`: For random text selection
- `unittest`: For unit testing

**External Libraries:**
- `Flask`: Web framework for browser-based interface (install with `pip3 install Flask`)

### 5. Test Cases

Comprehensive unit tests are provided in `test_typing_test.py`:

- **TestQueue**: Tests queue operations (enqueue, dequeue, peek, size)
- **TestMinHeap**: Tests heap operations (push, pop, peek)
- **TestTypingStats**: Tests statistics tracking, WPM, and accuracy calculations
- **TestTextManager**: Tests text processing and character accuracy
- **TestWordDictionary**: Tests binary search algorithm
- **TestMergeSort**: Tests merge sort algorithm
- **TestTypingTest**: Tests main typing test class
- **TestIntegration**: Integration tests combining multiple components

### 6. How to Run

#### Running in Web Browser (Recommended)

1. **Install Flask** (if not already installed):
   ```bash
   pip3 install Flask
   ```

2. **Start the web server**:
   ```bash
   python3 app.py
   ```

3. **Open your browser** and navigate to:
   ```
   http://localhost:5001
   ```

4. Click "Start" and begin typing!

The web interface provides:
- Real-time WPM and accuracy tracking
- Visual feedback (green for correct, red for incorrect)
- 30-second countdown timer
- Final results display

#### Running in Console

```bash
python3 typing_test.py
```

The application will:
1. Display a random text
2. Track your typing in real-time
3. Display WPM and accuracy
4. Show final results when complete

#### Running Tests

```bash
python3 -m unittest test_typing_test.py
```

Or with verbose output:

```bash
python3 -m unittest test_typing_test.py -v
```

### 7. Expected Functionality

- **Text Display**: Shows text to be typed
- **Timer**: 30-second countdown timer
- **Real-time Tracking**: Updates WPM and accuracy as you type
- **Character Validation**: Checks each character for correctness
- **Final Results**: Displays comprehensive statistics at the end

### 8. Current Limitations

- Console-based interface (no GUI)
- Simplified input handling (for console)
- No persistent storage of results
- No user authentication or history
- Basic error handling (as per requirements)

### 9. Future Improvements

- Add GUI using tkinter or web interface
- Implement result history and leaderboards
- Add different difficulty levels using heap priority
- Implement word suggestions using binary search
- Add more sophisticated statistics tracking
- Support for custom text input

## Project Structure

```
monkey_type_clone/
├── typing_test.py          # Main application code
├── test_typing_test.py     # Unit tests
├── README.md               # This file
├── index.html              # (Legacy web version)
├── style.css               # (Legacy web version)
└── script.js               # (Legacy web version)
```

## Algorithm Analysis

### Binary Search
- **Time Complexity**: O(log n)
- **Space Complexity**: O(1)
- **Use Case**: Efficient word lookup in sorted dictionary

### Merge Sort
- **Time Complexity**: O(n log n)
- **Space Complexity**: O(n)
- **Use Case**: Sorting test results by performance metrics

### Queue Operations
- **Time Complexity**: O(1) for enqueue/dequeue
- **Space Complexity**: O(n)
- **Use Case**: Managing text chunks in order

### Heap Operations
- **Time Complexity**: O(log n) for push/pop
- **Space Complexity**: O(n)
- **Use Case**: Priority queue for word difficulty management

## References

- Python Documentation: https://docs.python.org/3/
- CS313E Course Materials
- Data Structures and Algorithms concepts from class

