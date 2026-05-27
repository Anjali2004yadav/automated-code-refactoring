#!/usr/bin/env python3
"""
RefAgent - Example Python File for Testing
Contains various code examples with different refactoring needs
"""

# ============================================================================
# EXAMPLE 1: Even Numbers Function (Needs List Comprehension)
# ============================================================================

def get_even_numbers_before(numbers):
    """
    Get even numbers from a list - BEFORE refactoring
    This uses a manual loop and could be improved with list comprehension
    """
    result = []
    for i in range(len(numbers)):
        if numbers[i] % 2 == 0:
            result.append(numbers[i])
    return result

def get_even_numbers_after(numbers):
    """
    Get even numbers from a list - AFTER refactoring
    Using list comprehension (more Pythonic)
    """
    return [x for x in numbers if x % 2 == 0]

# ============================================================================
# EXAMPLE 2: Average Calculator (Needs Built-in Functions)
# ============================================================================

def calculate_average_before(numbers):
    """
    Calculate average of numbers - BEFORE refactoring
    Manual sum and count
    """
    total = 0
    count = 0
    for i in range(len(numbers)):
        total = total + numbers[i]
        count = count + 1
    
    if count == 0:
        return 0
    
    return total / count

def calculate_average_after(numbers):
    """
    Calculate average of numbers - AFTER refactoring
    Using built-in sum() and len()
    """
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

# ============================================================================
# EXAMPLE 3: Above/Below Average Split (Multiple Improvements)
# ============================================================================

def split_by_average_before(numbers):
    """
    Split numbers into above and below average - BEFORE refactoring
    Multiple loops, manual calculations
    """
    if not numbers:
        return [], []
    
    total = 0
    count = 0
    for i in range(len(numbers)):
        total = total + numbers[i]
        count = count + 1
    
    average = total / count
    
    above = []
    below = []
    for i in range(len(numbers)):
        if numbers[i] > average:
            above.append(numbers[i])
        else:
            below.append(numbers[i])
    
    return above, below

def split_by_average_after(numbers):
    """
    Split numbers into above and below average - AFTER refactoring
    Using built-in functions and list comprehensions
    """
    if not numbers:
        return [], []
    
    avg = sum(numbers) / len(numbers)
    above = [x for x in numbers if x > avg]
    below = [x for x in numbers if x < avg]
    
    return above, below

# ============================================================================
# EXAMPLE 4: String Builder (String Concatenation Issues)
# ============================================================================

def build_message_before(items):
    """
    Build a message from items - BEFORE refactoring
    String concatenation in loop (inefficient)
    """
    result = ""
    for i in range(len(items)):
        result = result + "Item " + str(i) + ": " + items[i] + "\n"
    return result

def build_message_after(items):
    """
    Build a message from items - AFTER refactoring
    Using join and list comprehension (more efficient)
    """
    return "\n".join(f"Item {i}: {item}" for i, item in enumerate(items))

# ============================================================================
# EXAMPLE 5: Complex Data Processing (Multiple Issues)
# ============================================================================

def process_data_before(data):
    """
    Complex data processing - BEFORE refactoring
    Multiple issues: manual loops, repeated code, no edge case handling
    """
    if len(data) == 0:
        return {
            "sum": 0,
            "average": 0,
            "max": 0,
            "min": 0,
            "above_avg": [],
            "below_avg": []
        }
    
    # Calculate sum and average
    total = 0
    for i in range(len(data)):
        total = total + data[i]
    average = total / len(data)
    
    # Find max and min
    max_val = data[0]
    min_val = data[0]
    for i in range(len(data)):
        if data[i] > max_val:
            max_val = data[i]
        if data[i] < min_val:
            min_val = data[i]
    
    # Split above/below average
    above = []
    below = []
    for i in range(len(data)):
        if data[i] > average:
            above.append(data[i])
        else:
            below.append(data[i])
    
    return {
        "sum": total,
        "average": average,
        "max": max_val,
        "min": min_val,
        "above_avg": above,
        "below_avg": below
    }

def process_data_after(data):
    """
    Complex data processing - AFTER refactoring
    Using built-in functions and list comprehensions
    """
    if not data:
        return {
            "sum": 0,
            "average": 0,
            "max": 0,
            "min": 0,
            "above_avg": [],
            "below_avg": []
        }
    
    total = sum(data)
    avg = total / len(data)
    
    return {
        "sum": total,
        "average": avg,
        "max": max(data),
        "min": min(data),
        "above_avg": [x for x in data if x > avg],
        "below_avg": [x for x in data if x < avg]
    }

# ============================================================================
# EXAMPLE 6: Factorial Function (Different Approaches)
# ============================================================================

def factorial_iterative_before(n):
    """
    Calculate factorial iteratively - BEFORE refactoring
    Manual loop
    """
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result

def factorial_iterative_after(n):
    """
    Calculate factorial iteratively - AFTER refactoring
    Using math.prod (Python 3.8+)
    """
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    
    import math
    return math.prod(range(1, n + 1))

def factorial_recursive(n):
    """
    Calculate factorial recursively (alternative approach)
    """
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)

# ============================================================================
# EXAMPLE 7: Dictionary Word Counter
# ============================================================================

def count_words_before(text):
    """
    Count word frequencies - BEFORE refactoring
    Manual counting with if/else
    """
    words = text.split()
    word_count = {}
    
    for i in range(len(words)):
        word = words[i]
        found = False
        for key in word_count:
            if key == word:
                word_count[key] = word_count[key] + 1
                found = True
                break
        if not found:
            word_count[word] = 1
    
    return word_count

def count_words_after(text):
    """
    Count word frequencies - AFTER refactoring
    Using dict.get() for cleaner code
    """
    words = text.split()
    word_count = {}
    
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1
    
    return word_count

# ============================================================================
# EXAMPLE 8: Matrix Operations
# ============================================================================

def transpose_matrix_before(matrix):
    """
    Transpose a matrix - BEFORE refactoring
    Nested loops with indices
    """
    if not matrix:
        return []
    
    rows = len(matrix)
    cols = len(matrix[0])
    
    result = []
    for j in range(cols):
        new_row = []
        for i in range(rows):
            new_row.append(matrix[i][j])
        result.append(new_row)
    
    return result

def transpose_matrix_after(matrix):
    """
    Transpose a matrix - AFTER refactoring
    Using zip in a list comprehension
    """
    return [list(row) for row in zip(*matrix)] if matrix else []

# ============================================================================
# EXAMPLE 9: Prime Number Checker
# ============================================================================

def is_prime_before(n):
    """
    Check if number is prime - BEFORE refactoring
    Manual loop with multiple conditions
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    
    for i in range(2, n):
        if n % i == 0:
            return False
    
    return True

def is_prime_after(n):
    """
    Check if number is prime - AFTER refactoring
    Optimized with early returns and better range
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    
    return True

# ============================================================================
# EXAMPLE 10: File Processor Simulation
# ============================================================================

def process_file_lines_before(lines):
    """
    Process file lines - BEFORE refactoring
    Multiple loops and manual string operations
    """
    # Remove empty lines
    non_empty = []
    for i in range(len(lines)):
        if lines[i].strip():
            non_empty.append(lines[i])
    
    # Strip whitespace
    stripped = []
    for i in range(len(non_empty)):
        stripped.append(non_empty[i].strip())
    
    # Convert to uppercase
    upper = []
    for i in range(len(stripped)):
        upper.append(stripped[i].upper())
    
    return upper

def process_file_lines_after(lines):
    """
    Process file lines - AFTER refactoring
    Chained operations with list comprehensions
    """
    return [line.strip().upper() for line in lines if line.strip()]

# ============================================================================
# MAIN FUNCTION - Test all examples
# ============================================================================

def main():
    """Main function to test all examples"""
    
    print("="*80)
    print("REFAGENT - EXAMPLE TEST SUITE")
    print("="*80)
    
    # Test data
    numbers = [10, 20, 30, 40, 50, 15, 25, 35, 45, 55]
    words = ["apple", "banana", "cherry", "date", "elderberry"]
    text = "the cat and the dog and the bird and the cat"
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    lines = ["  line1  ", "", "  line2  ", "  line3  ", ""]
    
    print("\n📋 TEST 1: Even Numbers")
    print(f"   Before: {get_even_numbers_before(numbers)}")
    print(f"   After:  {get_even_numbers_after(numbers)}")
    
    print("\n📋 TEST 2: Average Calculator")
    print(f"   Before: {calculate_average_before(numbers)}")
    print(f"   After:  {calculate_average_after(numbers)}")
    
    print("\n📋 TEST 3: Split by Average")
    above_before, below_before = split_by_average_before(numbers)
    above_after, below_after = split_by_average_after(numbers)
    print(f"   Before - Above: {above_before}, Below: {below_before}")
    print(f"   After  - Above: {above_after}, Below: {below_after}")
    
    print("\n📋 TEST 4: String Builder")
    print(f"   Before:\n{build_message_before(words)}")
    print(f"   After:\n{build_message_after(words)}")
    
    print("\n📋 TEST 5: Complex Data Processing")
    before_result = process_data_before(numbers)
    after_result = process_data_after(numbers)
    print(f"   Before - Sum: {before_result['sum']}, Avg: {before_result['average']:.2f}")
    print(f"   After  - Sum: {after_result['sum']}, Avg: {after_result['average']:.2f}")
    
    print("\n📋 TEST 6: Factorial")
    print(f"   Iterative Before: {factorial_iterative_before(5)}")
    print(f"   Iterative After:  {factorial_iterative_after(5)}")
    print(f"   Recursive:        {factorial_recursive(5)}")
    
    print("\n📋 TEST 7: Word Counter")
    print(f"   Before: {count_words_before(text)}")
    print(f"   After:  {count_words_after(text)}")
    
    print("\n📋 TEST 8: Matrix Transpose")
    print(f"   Before: {transpose_matrix_before(matrix)}")
    print(f"   After:  {transpose_matrix_after(matrix)}")
    
    print("\n📋 TEST 9: Prime Checker")
    test_primes = [2, 3, 17, 19, 97, 100]
    for n in test_primes:
        print(f"   {n}: Before={is_prime_before(n)}, After={is_prime_after(n)}")
    
    print("\n📋 TEST 10: File Processor")
    print(f"   Before: {process_file_lines_before(lines)}")
    print(f"   After:  {process_file_lines_after(lines)}")
    
    print("\n" + "="*80)
    print("✅ All examples executed successfully!")
    print("="*80)

if __name__ == "__main__":
    main()