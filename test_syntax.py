#!/usr/bin/env python3
"""
RefAgent - Syntax Checker Test Suite
Tests the syntax checker with various Python code examples
MSc AI Final Year Project 2026
"""

import sys
import os
import traceback
from typing import Dict, List, Any, Tuple

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import syntax checker
try:
    from core.syntax_checker import SyntaxChecker
    CHECKER_AVAILABLE = True
except ImportError as e:
    CHECKER_AVAILABLE = False
    print(f"❌ Error importing SyntaxChecker: {e}")
    print("   Make sure core/syntax_checker.py exists")


class SyntaxTestSuite:
    """
    Test suite for Python syntax checker.
    Contains various code examples with and without syntax errors.
    """
    
    def __init__(self):
        self.checker = SyntaxChecker() if CHECKER_AVAILABLE else None
        self.passed_tests = 0
        self.failed_tests = 0
        self.total_tests = 0
    
    def print_header(self, title: str):
        """Print formatted header"""
        print("\n" + "="*80)
        print(f" {title}")
        print("="*80)
    
    def print_result(self, test_name: str, passed: bool, details: str = ""):
        """Print test result with pass/fail status"""
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"\n{status} | {test_name}")
        if details:
            print(f"   {details}")
    
    def run_test(self, name: str, code: str, should_have_error: bool) -> bool:
        """
        Run a single syntax test
        
        Args:
            name: Test name
            code: Python code to test
            should_have_error: Whether code should have syntax error
            
        Returns:
            True if test passed, False otherwise
        """
        self.total_tests += 1
        
        if not self.checker:
            print(f"⚠️ Skipping test '{name}' - syntax checker not available")
            return False
        
        try:
            result = self.checker.check_syntax(code)
            
            has_error = result.get('has_error', False)
            passed = (has_error == should_have_error)
            
            details = []
            if has_error:
                details.append(f"Error: {result.get('message', 'Unknown')}")
                if result.get('line'):
                    details.append(f"Line: {result.get('line')}")
                if result.get('explanation'):
                    details.append(f"Explanation: {result.get('explanation')}")
            
            if passed:
                self.passed_tests += 1
            else:
                self.failed_tests += 1
            
            self.print_result(name, passed, "\n      ".join(details))
            return passed
            
        except Exception as e:
            self.failed_tests += 1
            self.print_result(name, False, f"Exception: {str(e)}")
            traceback.print_exc()
            return False
    
    # ========================================================================
    # TEST CASES - Code with Syntax Errors
    # ========================================================================
    
    def test_missing_colon(self):
        """Test 1: Missing colon after function definition"""
        code = """def hello(name)
    print(f"Hello, {name}!")
    return True"""
        return self.run_test(
            "Missing colon",
            code,
            should_have_error=True
        )
    
    def test_unclosed_string(self):
        """Test 2: Unclosed string literal"""
        code = """message = "Hello World
print(message)"""
        return self.run_test(
            "Unclosed string",
            code,
            should_have_error=True
        )
    
    def test_invalid_indentation(self):
        """Test 3: Invalid indentation"""
        code = """def test():
print("wrong indent")
    return True"""
        return self.run_test(
            "Invalid indentation",
            code,
            should_have_error=True
        )
    
    def test_missing_parenthesis(self):
        """Test 4: Missing closing parenthesis"""
        code = """print("Hello"
x = 10"""
        return self.run_test(
            "Missing parenthesis",
            code,
            should_have_error=True
        )
    
    def test_invalid_character(self):
        """Test 5: Invalid character in code"""
        code = """x = 10 @ 20
print(x)"""
        return self.run_test(
            "Invalid character",
            code,
            should_have_error=True
        )
    
    def test_missing_operator(self):
        """Test 6: Missing operator between numbers"""
        code = """x = 5 3
y = x + 10"""
        return self.run_test(
            "Missing operator",
            code,
            should_have_error=True
        )
    
    def test_invalid_variable_name(self):
        """Test 7: Invalid variable name (starts with number)"""
        code = """123var = 10
print(123var)"""
        return self.run_test(
            "Invalid variable name",
            code,
            should_have_error=True
        )
    
    def test_multiple_statements(self):
        """Test 8: Multiple statements on same line"""
        code = """x = 5 y = 10 z = x + y
print(z)"""
        return self.run_test(
            "Multiple statements",
            code,
            should_have_error=True
        )
    
    def test_unexpected_eof(self):
        """Test 9: Unexpected end of file"""
        code = """def test():
    x = 10
    if x > 0:
        print("Positive")"""
        # Missing closing for function
        return self.run_test(
            "Unexpected EOF",
            code,
            should_have_error=True
        )
    
    def test_mismatched_brackets(self):
        """Test 10: Mismatched brackets"""
        code = """data = [1, 2, 3, 4, 5
print(data)"""
        return self.run_test(
            "Mismatched brackets",
            code,
            should_have_error=True
        )
    
    def test_wrong_keyword(self):
        """Test 11: Wrong keyword usage"""
        code = """function add(a, b):
    return a + b"""
        return self.run_test(
            "Wrong keyword",
            code,
            should_have_error=True
        )
    
    def test_missing_import(self):
        """Test 12: This is NOT a syntax error - should pass"""
        code = """import math
print(math.pi)"""
        return self.run_test(
            "Valid import (no error)",
            code,
            should_have_error=False
        )
    
    # ========================================================================
    # TEST CASES - Valid Code (No Errors)
    # ========================================================================
    
    def test_valid_function(self):
        """Test 13: Valid function definition"""
        code = """def add(a, b):
    return a + b

result = add(5, 3)
print(result)"""
        return self.run_test(
            "Valid function",
            code,
            should_have_error=False
        )
    
    def test_valid_class(self):
        """Test 14: Valid class definition"""
        code = """class Person:
    def __init__(self, name):
        self.name = name
    
    def greet(self):
        return f"Hello, {self.name}"

p = Person("Alice")
print(p.greet())"""
        return self.run_test(
            "Valid class",
            code,
            should_have_error=False
        )
    
    def test_valid_list_comprehension(self):
        """Test 15: Valid list comprehension"""
        code = """numbers = [1, 2, 3, 4, 5]
squares = [x**2 for x in numbers]
print(squares)"""
        return self.run_test(
            "Valid list comprehension",
            code,
            should_have_error=False
        )
    
    def test_valid_lambda(self):
        """Test 16: Valid lambda function"""
        code = """add = lambda x, y: x + y
result = add(10, 20)
print(result)"""
        return self.run_test(
            "Valid lambda",
            code,
            should_have_error=False
        )
    
    def test_valid_decorator(self):
        """Test 17: Valid decorator usage"""
        code = """def timer(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result
    return wrapper

@timer
def slow_function():
    return "Done"

print(slow_function())"""
        return self.run_test(
            "Valid decorator",
            code,
            should_have_error=False
        )
    
    def test_valid_context_manager(self):
        """Test 18: Valid context manager"""
        code = """with open('test.txt', 'w') as f:
    f.write('Hello')"""
        return self.run_test(
            "Valid context manager",
            code,
            should_have_error=False
        )
    
    def test_valid_try_except(self):
        """Test 19: Valid try-except block"""
        code = """try:
    x = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")"""
        return self.run_test(
            "Valid try-except",
            code,
            should_have_error=False
        )
    
    def test_valid_async_function(self):
        """Test 20: Valid async function (Python 3.7+)"""
        code = """import asyncio

async def say_hello():
    await asyncio.sleep(1)
    print("Hello")

async def main():
    await say_hello()

# asyncio.run(main())  # Commented out to avoid actual execution"""
        return self.run_test(
            "Valid async function",
            code,
            should_have_error=False
        )
    
    # ========================================================================
    # EDGE CASES
    # ========================================================================
    
    def test_empty_code(self):
        """Test 21: Empty code"""
        code = ""
        return self.run_test(
            "Empty code",
            code,
            should_have_error=False
        )
    
    def test_only_comments(self):
        """Test 22: Only comments"""
        code = """# This is a comment
# Another comment
# No actual code"""
        return self.run_test(
            "Only comments",
            code,
            should_have_error=False
        )
    
    def test_very_long_code(self):
        """Test 23: Very long code (stress test)"""
        code = "x = 1\n" * 1000 + "print('Done')"
        return self.run_test(
            "Long code (1000+ lines)",
            code,
            should_have_error=False
        )
    
    def test_unicode_chars(self):
        """Test 24: Unicode characters in string"""
        code = """message = "Hello 世界"
print(message)"""
        return self.run_test(
            "Unicode characters",
            code,
            should_have_error=False
        )
    
    def test_fstring_syntax(self):
        """Test 25: f-string syntax"""
        code = """name = "World"
message = f"Hello, {name.upper()}!"
print(message)"""
        return self.run_test(
            "f-string syntax",
            code,
            should_have_error=False
        )
    
    # ========================================================================
    # RUN ALL TESTS
    # ========================================================================
    
    def run_all_tests(self):
        """Run all syntax tests"""
        self.print_header("🔍 REFAGENT SYNTAX CHECKER TEST SUITE")
        
        if not self.checker:
            print("\n❌ Syntax checker not available. Tests cannot run.")
            return False
        
        print(f"\n📋 Running syntax tests with Python {sys.version_info.major}.{sys.version_info.minor}")
        
        # Run all test methods
        test_methods = [
            self.test_missing_colon,
            self.test_unclosed_string,
            self.test_invalid_indentation,
            self.test_missing_parenthesis,
            self.test_invalid_character,
            self.test_missing_operator,
            self.test_invalid_variable_name,
            self.test_multiple_statements,
            self.test_unexpected_eof,
            self.test_mismatched_brackets,
            self.test_wrong_keyword,
            self.test_missing_import,
            self.test_valid_function,
            self.test_valid_class,
            self.test_valid_list_comprehension,
            self.test_valid_lambda,
            self.test_valid_decorator,
            self.test_valid_context_manager,
            self.test_valid_try_except,
            self.test_valid_async_function,
            self.test_empty_code,
            self.test_only_comments,
            self.test_very_long_code,
            self.test_unicode_chars,
            self.test_fstring_syntax,
        ]
        
        for test_method in test_methods:
            try:
                test_method()
            except Exception as e:
                print(f"\n❌ Error in {test_method.__name__}: {e}")
                self.failed_tests += 1
        
        self.print_summary()
        
        return self.failed_tests == 0
    
    def print_summary(self):
        """Print test summary"""
        self.print_header("📊 TEST SUMMARY")
        
        print(f"\n📊 Total Tests:  {self.total_tests}")
        print(f"✅ Passed:       {self.passed_tests}")
        print(f"❌ Failed:       {self.failed_tests}")
        
        if self.total_tests > 0:
            pass_rate = (self.passed_tests / self.total_tests) * 100
            print(f"📈 Pass Rate:    {pass_rate:.1f}%")
        
        if self.failed_tests == 0:
            print("\n🎉 ALL TESTS PASSED! Syntax checker is working correctly.")
        else:
            print(f"\n⚠️  {self.failed_tests} test(s) failed. Review the errors above.")


def check_checker_installation():
    """Check if syntax checker is properly installed"""
    print("\n🔧 Checking Syntax Checker Installation...")
    
    if not CHECKER_AVAILABLE:
        print("❌ SyntaxChecker module not found")
        return False
    
    try:
        checker = SyntaxChecker()
        print("✅ SyntaxChecker instantiated successfully")
        
        # Test basic functionality
        test_code = "x = 10"
        result = checker.check_syntax(test_code)
        
        if not result.get('has_error'):
            print("✅ Basic syntax check works")
        else:
            print("❌ Basic syntax check failed")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Error testing SyntaxChecker: {e}")
        return False


def main():
    """Main function"""
    print("\n" + "="*80)
    print("🧪 REFAGENT - SYNTAX CHECKER TEST SUITE")
    print("="*80)
    
    # Check installation
    if not check_checker_installation():
        print("\n❌ Syntax checker installation check failed. Exiting.")
        return 1
    
    # Run tests
    suite = SyntaxTestSuite()
    success = suite.run_all_tests()
    
    print("\n" + "="*80)
    
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())