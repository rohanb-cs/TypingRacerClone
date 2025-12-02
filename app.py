"""
Flask web application for MonkeyType Clone.
Serves the typing test in a web browser interface.
"""

from flask import Flask, render_template, jsonify, request
from typing_test import TypingTest
import json
import time

app = Flask(__name__)

# Global test instance (in production, use session management)
test_instances = {}
used_texts = []  # Track used texts to ensure different prompts

@app.route('/')
def index():
    """Render the main typing test page."""
    return render_template('index.html')

@app.route('/api/start', methods=['POST'])
def start_test():
    """Start a new typing test with a different prompt each time."""
    data = request.json
    test_duration = data.get('duration', 15)
    
    # Create new test instance
    test = TypingTest(test_duration=test_duration)
    
    # Ensure different text each time
    available_texts = [t for t in TypingTest.SAMPLE_TEXTS if t not in used_texts]
    if not available_texts:
        # Reset if all texts have been used
        used_texts.clear()
        available_texts = TypingTest.SAMPLE_TEXTS
    
    import random
    text = random.choice(available_texts)
    used_texts.append(text)
    
    # Start test with selected text
    test.start_test(text)
    
    # Store test instance (using simple ID - in production use session)
    import uuid
    test_id = str(uuid.uuid4())
    test_instances[test_id] = test
    
    return jsonify({
        'test_id': test_id,
        'text': text,
        'duration': test_duration
    })

@app.route('/api/process', methods=['POST'])
def process_input():
    """Process user input and return status."""
    data = request.json
    test_id = data.get('test_id')
    user_input = data.get('input', '')
    
    if test_id not in test_instances:
        return jsonify({'error': 'Test not found'}), 404
    
    test = test_instances[test_id]
    
    if not test.is_active():
        # Test ended, return final results
        results = test.get_final_results()
        return jsonify({
            'is_active': False,
            'results': results
        })
    
    # Process input character by character - compare directly to expected text
    if test._text_manager:
        expected_text = test._text_manager._text
        
        # Process only new characters (avoid double-counting)
        for i in range(test._last_processed_length, len(user_input)):
            char = user_input[i]
            if i < len(expected_text):
                # Direct character comparison - character matches expected position
                is_correct = (char == expected_text[i])
                # Also update TextManager for word tracking (but don't rely on it for correctness)
                if is_correct:
                    test._text_manager.process_char(char)
            else:
                # Character beyond expected text (extra character) - always incorrect
                is_correct = False
            test._stats.record_char(is_correct)
        
        # Update last processed length
        test._last_processed_length = len(user_input)
    
    status = test.process_input(user_input)
    
    # Check if test ended (text complete or time up)
    if not status.get('is_active', True):
        # Test ended, return final results
        results = test.get_final_results()
        return jsonify({
            'is_active': False,
            'results': results
        })
    
    return jsonify(status)

@app.route('/api/end', methods=['POST'])
def end_test():
    """End the current test and return final results."""
    data = request.json
    test_id = data.get('test_id')
    
    if test_id not in test_instances:
        return jsonify({'error': 'Test not found'}), 404
    
    test = test_instances[test_id]
    test.end_test()
    results = test.get_final_results()
    
    # Clean up
    del test_instances[test_id]
    
    return jsonify({
        'success': True,
        'results': results
    })

@app.route('/api/status', methods=['POST'])
def get_status():
    """Get current test status."""
    data = request.json
    test_id = data.get('test_id')
    
    if test_id not in test_instances:
        return jsonify({'error': 'Test not found'}), 404
    
    test = test_instances[test_id]
    
    if not test.is_active():
        results = test.get_final_results()
        return jsonify({
            'is_active': False,
            'results': results
        })
    
    status = {
        'is_active': True,
        'wpm': round(test._stats.calculate_wpm(), 1),
        'raw_wpm': round(test._stats.calculate_raw_wpm(), 1),
        'accuracy': round(test._stats.calculate_accuracy(), 2),
        'time_remaining': max(0, test._test_duration - (time.time() - test._start_time))
    }
    
    return jsonify(status)

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5001)

