"""
Simple demo script to show how to use the TypingTest class programmatically.
"""

from typing_test import TypingTest

def demo():
    """Demonstrate the typing test functionality."""
    print("=" * 60)
    print("MonkeyType Clone - Demo")
    print("=" * 60)
    print()
    
    # Create a typing test
    test = TypingTest(test_duration=30)
    
    # Start with a custom text
    text = test.start_test("The quick brown fox jumps over the lazy dog")
    
    print(f"Text to type: {text}\n")
    print("Simulating typing...")
    
    # Simulate typing the text
    user_input = "The quick brown fox jumps over the lazy dog"
    
    # Process input character by character
    for i in range(len(user_input)):
        current_input = user_input[:i+1]
        status = test.process_input(current_input)
        
        if status:
            print(f"Progress: {status['progress']:.1f}% | "
                  f"WPM: {status['wpm']} | "
                  f"Accuracy: {status['accuracy']:.1f}%")
    
    # End the test
    test.end_test()
    results = test.get_final_results()
    
    print("\n" + "=" * 60)
    print("Final Results:")
    print("=" * 60)
    for key, value in results.items():
        if isinstance(value, float):
            print(f"{key.capitalize()}: {value:.2f}")
        else:
            print(f"{key.capitalize()}: {value}")
    print("=" * 60)

if __name__ == "__main__":
    demo()

