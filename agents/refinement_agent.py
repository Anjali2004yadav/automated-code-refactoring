"""
Refinement Agent - Fixes code based on test feedback
"""

class RefinementAgent:
    """Agent responsible for refining code based on test feedback"""
    
    def __init__(self, model: str = "codellama:7b"):
        self.model = model
        self.max_iterations = 2
    
    def refine(self, original_code: str, current_code: str, test_results: dict, iteration: int = 1) -> dict:
        """
        Refine code based on test feedback
        
        Args:
            original_code: Original code before refactoring
            current_code: Current code that needs refinement
            test_results: Results from testing agent
            iteration: Current iteration number
            
        Returns:
            dict with status, code, and message
        """
        
        # Skip refinement if no tests failed
        if test_results.get("tests_failed", 0) == 0:
            return {
                "status": "no_issues",
                "code": current_code,
                "iteration": iteration,
                "message": "No issues to refine"
            }
        
        # Check if max iterations reached
        if iteration > self.max_iterations:
            return {
                "status": "max_iterations_reached",
                "code": current_code,
                "iteration": iteration,
                "message": f"Max iterations ({self.max_iterations}) reached"
            }
        
        # Simple refinement - try to fix common issues
        fixed_code = self._simple_fix(original_code, current_code, test_results)
        
        if fixed_code != current_code:
            return {
                "status": "refined",
                "code": fixed_code,
                "iteration": iteration,
                "message": "Applied simple fixes"
            }
        
        return {
            "status": "no_change",
            "code": current_code,
            "iteration": iteration,
            "message": "No fixes applied"
        }
    
    def _simple_fix(self, original: str, current: str, test_results: dict) -> str:
        """Apply simple fixes based on test results"""
        # In a real implementation, this would analyze test failures
        # and apply specific fixes
        return current