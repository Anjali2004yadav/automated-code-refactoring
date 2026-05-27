#!/usr/bin/env python3
"""
RefAgent - Refactored Code Output File
This file contains examples of code that has been successfully refactored by RefAgent
MSc AI Final Year Project 2026
"""

# ============================================================================
# EXAMPLE 1: Even Numbers Function (Refactored with List Comprehension)
# ============================================================================

def get_even_numbers(numbers):
    """
    Get even numbers from a list using list comprehension.
    
    Args:
        numbers: List of integers
        
    Returns:
        List containing only even numbers
    """
    return [x for x in numbers if x % 2 == 0]


# ============================================================================
# EXAMPLE 2: Average Calculator (Refactored with Built-in Functions)
# ============================================================================

def calculate_average(numbers):
    """
    Calculate average of numbers using built-in functions.
    
    Args:
        numbers: List of numbers
        
    Returns:
        Average value, or 0 for empty list
    """
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


# ============================================================================
# EXAMPLE 3: Above/Below Average Split (Refactored with List Comprehensions)
# ============================================================================

def split_by_average(numbers):
    """
    Split numbers into above and below average lists.
    
    Args:
        numbers: List of numbers
        
    Returns:
        Tuple of (above_average, below_average) lists
    """
    if not numbers:
        return [], []
    
    avg = sum(numbers) / len(numbers)
    above = [x for x in numbers if x > avg]
    below = [x for x in numbers if x < avg]
    
    return above, below


# ============================================================================
# EXAMPLE 4: String Builder (Refactored with join())
# ============================================================================

def build_message(items):
    """
    Build a formatted message from items using join.
    
    Args:
        items: List of strings
        
    Returns:
        Formatted message string
    """
    return "\n".join(f"Item {i}: {item}" for i, item in enumerate(items))


# ============================================================================
# EXAMPLE 5: Complex Data Processing (Fully Refactored)
# ============================================================================

def process_data(data):
    """
    Process data with comprehensive statistics.
    
    Args:
        data: List of numbers
        
    Returns:
        Dictionary with statistics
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
# EXAMPLE 6: Factorial (Multiple Versions)
# ============================================================================

def factorial_iterative(n):
    """
    Calculate factorial iteratively.
    
    Args:
        n: Non-negative integer
        
    Returns:
        Factorial of n
        
    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def factorial_recursive(n):
    """
    Calculate factorial recursively.
    
    Args:
        n: Non-negative integer
        
    Returns:
        Factorial of n
        
    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)


# ============================================================================
# EXAMPLE 7: Word Counter (Refactored with dict.get())
# ============================================================================

def count_words(text):
    """
    Count word frequencies in text.
    
    Args:
        text: Input string
        
    Returns:
        Dictionary with word counts
    """
    words = text.split()
    word_count = {}
    
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1
    
    return word_count


# ============================================================================
# EXAMPLE 8: Matrix Transpose (Refactored with zip())
# ============================================================================

def transpose_matrix(matrix):
    """
    Transpose a matrix.
    
    Args:
        matrix: 2D list
        
    Returns:
        Transposed matrix
    """
    return [list(row) for row in zip(*matrix)] if matrix else []


# ============================================================================
# EXAMPLE 9: Prime Checker (Optimized)
# ============================================================================

def is_prime(n):
    """
    Check if a number is prime (optimized).
    
    Args:
        n: Integer to check
        
    Returns:
        True if prime, False otherwise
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
# EXAMPLE 10: File Processor (Refactored with Chained Comprehensions)
# ============================================================================

def process_file_lines(lines):
    """
    Process file lines - remove empty, strip, uppercase.
    
    Args:
        lines: List of strings
        
    Returns:
        Processed lines
    """
    return [line.strip().upper() for line in lines if line.strip()]


# ============================================================================
# EXAMPLE 11: Data Validator (Clean Code)
# ============================================================================

def validate_input(data, min_value=None, max_value=None, allow_none=False):
    """
    Validate input data with multiple conditions.
    
    Args:
        data: Input value to validate
        min_value: Minimum allowed value
        max_value: Maximum allowed value
        allow_none: Whether None is allowed
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if data is None:
        return (allow_none, "Value cannot be None" if not allow_none else "OK")
    
    if min_value is not None and data < min_value:
        return (False, f"Value must be >= {min_value}")
    
    if max_value is not None and data > max_value:
        return (False, f"Value must be <= {max_value}")
    
    return (True, "OK")


# ============================================================================
# EXAMPLE 12: Safe Division (With Error Handling)
# ============================================================================

def safe_divide(a, b):
    """
    Safe division with error handling.
    
    Args:
        a: Numerator
        b: Denominator
        
    Returns:
        Tuple of (result, error_message)
    """
    try:
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            return (None, "Both arguments must be numbers")
        
        if b == 0:
            return (None, "Division by zero is not allowed")
        
        return (a / b, None)
    except Exception as e:
        return (None, f"Error: {str(e)}")


# ============================================================================
# EXAMPLE 13: Caching Decorator (Advanced Python)
# ============================================================================

def memoize(func):
    """
    Memoization decorator for caching function results.
    
    Args:
        func: Function to memoize
        
    Returns:
        Wrapped function with caching
    """
    cache = {}
    
    def wrapper(*args):
        if args in cache:
            return cache[args]
        result = func(*args)
        cache[args] = result
        return result
    
    return wrapper


@memoize
def fibonacci(n):
    """
    Calculate Fibonacci number with memoization.
    
    Args:
        n: Fibonacci index
        
    Returns:
        nth Fibonacci number
    """
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# ============================================================================
# EXAMPLE 14: Context Manager (Resource Handling)
# ============================================================================

class Timer:
    """Context manager for timing code execution."""
    
    def __enter__(self):
        self.start = __import__('time').time()
        return self
    
    def __exit__(self, *args):
        self.end = __import__('time').time()
        self.duration = self.end - self.start


# ============================================================================
# EXAMPLE 15: Data Class (Modern Python)
# ============================================================================

from dataclasses import dataclass
from typing import Optional


@dataclass
class Student:
    """Student data class."""
    name: str
    age: int
    grade: Optional[str] = None
    active: bool = True
    
    def __post_init__(self):
        """Validate after initialization."""
        if self.age < 0:
            raise ValueError("Age cannot be negative")
    
    def promote(self):
        """Promote student to next grade."""
        if self.grade:
            # Simple grade progression
            grades = ['A', 'B', 'C', 'D', 'F']
            if self.grade in grades:
                idx = grades.index(self.grade)
                if idx > 0:
                    self.grade = grades[idx - 1]
    
    def deactivate(self):
        """Deactivate student."""
        self.active = False


# ============================================================================
# MAIN FUNCTION - Test all refactored examples
# ============================================================================

def main():
    """Test all refactored examples."""
    
    print("="*80)
    print("📊 REFAGENT - REFACTORED CODE TEST SUITE")
    print("="*80)
    
    # Test data
    numbers = [10, 20, 30, 40, 50, 15, 25, 35, 45, 55]
    words = ["apple", "banana", "cherry", "date", "elderberry"]
    text = "the cat and the dog and the bird and the cat"
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    lines = ["  line1  ", "", "  line2  ", "  line3  ", ""]
    
    print("\n📋 TEST 1: Even Numbers")
    print(f"   Result: {get_even_numbers(numbers)}")
    
    print("\n📋 TEST 2: Average Calculator")
    print(f"   Result: {calculate_average(numbers):.2f}")
    
    print("\n📋 TEST 3: Split by Average")
    above, below = split_by_average(numbers)
    print(f"   Above: {above}")
    print(f"   Below: {below}")
    
    print("\n📋 TEST 4: String Builder")
    print(f"   Result:\n{build_message(words)}")
    
    print("\n📋 TEST 5: Complex Data Processing")
    result = process_data(numbers)
    print(f"   Sum: {result['sum']}")
    print(f"   Avg: {result['average']:.2f}")
    print(f"   Max: {result['max']}")
    print(f"   Min: {result['min']}")
    
    print("\n📋 TEST 6: Factorial")
    print(f"   Iterative (5): {factorial_iterative(5)}")
    print(f"   Recursive (5): {factorial_recursive(5)}")
    
    print("\n📋 TEST 7: Word Counter")
    print(f"   Result: {count_words(text)}")
    
    print("\n📋 TEST 8: Matrix Transpose")
    print(f"   Original: {matrix}")
    print(f"   Transposed: {transpose_matrix(matrix)}")
    
    print("\n📋 TEST 9: Prime Checker")
    test_primes = [2, 3, 17, 19, 97, 100]
    for n in test_primes:
        print(f"   {n}: {is_prime(n)}")
    
    print("\n📋 TEST 10: File Processor")
    print(f"   Result: {process_file_lines(lines)}")
    
    print("\n📋 TEST 11: Data Validator")
    print(f"   validate_input(5, min=0): {validate_input(5, min_value=0)}")
    print(f"   validate_input(-5, min=0): {validate_input(-5, min_value=0)}")
    
    print("\n📋 TEST 12: Safe Division")
    print(f"   10/2: {safe_divide(10, 2)}")
    print(f"   10/0: {safe_divide(10, 0)}")
    
    print("\n📋 TEST 13: Fibonacci with Memoization")
    print(f"   fib(10): {fibonacci(10)}")
    print(f"   fib(20): {fibonacci(20)}")
    
    print("\n📋 TEST 14: Context Manager")
    with Timer() as timer:
        fibonacci(30)
    print(f"   Time: {timer.duration:.4f}s")
    
    print("\n📋 TEST 15: Data Class")
    s = Student("Alice", 20, "B")
    print(f"   Before: {s}")
    s.promote()
    print(f"   After promote: {s}")
    s.deactivate()
    print(f"   After deactivate: {s}")
    
    print("\n" + "="*80)
    print("✅ All refactored examples executed successfully!")
    print("="*80)


if __name__ == "__main__":
    main()