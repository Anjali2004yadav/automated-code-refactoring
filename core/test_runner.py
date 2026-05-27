"""
Test Runner Module - Runs tests to verify refactored code correctness
"""

import subprocess
import tempfile
import os
import sys

class TestRunner:
    """Runs tests to verify refactored code correctness"""
    
    def __init__(self):
        self.python_executable = sys.executable
    
    def run_tests(self, original_code: str, refactored_code: str) -> dict:
        """
        Compare original and refactored code behavior
        
        Args:
            original_code: Original code string
            refactored_code: Refactored code string
            
        Returns:
            dict with test results
        """
        results = {
            "compilation_success": True,
            "tests_passed": 0,
            "tests_failed": 0,
            "errors": []
        }
        
        # Check syntax
        try:
            compile(refactored_code, '<string>', 'exec')
        except SyntaxError as e:
            results["compilation_success"] = False
            results["compilation_error"] = str(e)
            return results
        
        # Create temp files
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f1:
            f1.write(original_code)
            original_file = f1.name
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f2:
            f2.write(refactored_code)
            refactored_file = f2.name
        
        try:
            # Test with sample inputs
            test_inputs = [
                "[1, 2, 3, 4, 5]",
                "[10, 20, 30]",
                "[]"
            ]
            
            for test_input in test_inputs:
                # Run original
                orig = subprocess.run(
                    [self.python_executable, original_file],
                    input=test_input,
                    capture_output=True,
                    text=True,
                    timeout=2
                )
                
                # Run refactored
                ref = subprocess.run(
                    [self.python_executable, refactored_file],
                    input=test_input,
                    capture_output=True,
                    text=True,
                    timeout=2
                )
                
                if orig.stdout == ref.stdout:
                    results["tests_passed"] += 1
                else:
                    results["tests_failed"] += 1
                    results["errors"].append({
                        "input": test_input,
                        "expected": orig.stdout,
                        "got": ref.stdout
                    })
        
        except Exception as e:
            results["errors"].append({"error": str(e)})
        finally:
            try:
                os.unlink(original_file)
                os.unlink(refactored_file)
            except:
                pass
        
        return results
    










   