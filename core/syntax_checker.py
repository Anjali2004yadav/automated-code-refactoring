"""
Python Syntax Checker Module - Detects Python syntax errors
"""

import ast

class SyntaxChecker:
    """Check Python code for syntax errors"""
    
    def check_syntax(self, code: str) -> dict:
        """
        Check code for syntax errors
        
        Args:
            code: Python code string
            
        Returns:
            dict with error details
        """
        try:
            ast.parse(code)
            return {
                "has_error": False,
                "message": "No syntax errors found!"
            }
            
        except SyntaxError as e:
            lines = code.split('\n')
            error_line = lines[e.lineno - 1] if e.lineno else ""
            
            return {
                "has_error": True,
                "message": str(e),
                "line": e.lineno,
                "error_line": error_line,
                "explanation": self._get_explanation(str(e).lower())
            }
    
    def _get_explanation(self, error_text: str) -> str:
        """Get explanation for common errors"""
        explanations = {
            "expected ':'": "Missing colon (:)",
            "unexpected eof": "Code incomplete",
            "eol while scanning": "String not closed",
            "invalid syntax": "Invalid syntax",
        }
        
        for key, exp in explanations.items():
            if key in error_text:
                return exp
        
        return "Syntax error"