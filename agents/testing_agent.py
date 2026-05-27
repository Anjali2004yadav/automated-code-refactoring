"""
Testing Agent - Tests refactored code against original
"""

from core.test_runner import TestRunner

class TestingAgent:
    """Agent responsible for testing refactored code"""
    
    def __init__(self, model: str = "codellama:7b"):
        self.model = model
        self.test_runner = TestRunner()
    
    def test_code(self, original_code: str, refactored_code: str) -> dict:
        """
        Test refactored code against original
        
        Args:
            original_code: Original code before refactoring
            refactored_code: Refactored code to test
            
        Returns:
            dict with test results
        """
        
        # Run actual tests
        test_results = self.test_runner.run_tests(original_code, refactored_code)
        
        # If compilation failed
        if not test_results.get("compilation_success", True):
            return {
                "status": "compilation_failed",
                "test_results": test_results,
                "needs_refinement": True,
                "tests_passed": 0,
                "tests_failed": 0
            }
        
        # If all tests passed
        if test_results.get("tests_passed", 0) > 0 and test_results.get("tests_failed", 0) == 0:
            return {
                "status": "passed",
                "test_results": test_results,
                "needs_refinement": False,
                "tests_passed": test_results.get("tests_passed", 0),
                "tests_failed": 0,
                "message": "All tests passed!"
            }
        
        # Some tests failed
        return {
            "status": "failed",
            "test_results": test_results,
            "needs_refinement": True,
            "tests_passed": test_results.get("tests_passed", 0),
            "tests_failed": test_results.get("tests_failed", 0)
        }