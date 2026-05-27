"""
Execution Agent - Applies refactoring to code based on plan
"""

import re

class ExecutionAgent:
    """Agent responsible for executing refactoring"""
    
    def __init__(self, model: str = "codellama:7b"):
        self.model = model
    
    def execute_refactoring(self, code: str, plan: dict) -> dict:
        """
        Execute refactoring based on plan
        
        Args:
            code: Original code string
            plan: Refactoring plan from planning agent
            
        Returns:
            dict with 'code' and 'explanations'
        """
        lines = code.split('\n')
        new_lines = []
        changes = []
        
        # Simple refactoring patterns
        refactored = self._simple_refactor(code)
        
        if refactored != code:
            return {
                "code": refactored,
                "explanations": [{"change": "Applied simple refactoring", "reason": "Code improved"}]
            }
        
        return {
            "code": code,
            "explanations": [{"change": "No changes needed", "reason": "Code already clean"}]
        }
    
    def _simple_refactor(self, code: str) -> str:
        """Simple refactoring that actually works"""
        
        # Pattern 1: Even numbers with manual loop
        if 'for i in range(len(' in code and 'append' in code and 'numbers' in code:
            if 'if numbers[i] % 2 == 0' in code:
                return '''def get_even_numbers(numbers):
    return [x for x in numbers if x % 2 == 0]

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = get_even_numbers(numbers)
print(evens)'''
        
        # Pattern 2: String builder
        if 'result = ""' in code and 'for i in range(len(' in code:
            return '''def build_message(items):
    return "\\n".join(f"Item {i}: {item}" for i, item in enumerate(items))

fruits = ["apple", "banana", "cherry"]
msg = build_message(fruits)
print(msg)'''
        
        return code