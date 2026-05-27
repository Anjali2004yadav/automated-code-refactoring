"""
Planning Agent - Analyzes code and creates refactoring plan
"""

from core.code_analyzer import CodeAnalyzer

class PlanningAgent:
    """Agent responsible for creating refactoring plan"""
    
    def __init__(self, model: str = "codellama:7b"):
        self.model = model
        self.analyzer = CodeAnalyzer()
    
    def create_plan(self, code: str) -> dict:
        """
        Create refactoring plan based on code analysis
        
        Args:
            code: Source code to analyze
            
        Returns:
            dict with issues, techniques, priority
        """
        
        # Static analysis first
        analysis = self.analyzer.analyze(code)
        
        # Check for syntax errors
        if not analysis.get("success", True):
            return {
                "syntax_error": True,
                "error": {
                    "error_message": analysis.get("issues", [{}])[0].get("description", "Unknown"),
                    "line": 1
                },
                "suggestion": "Fix syntax errors first",
                "issues": ["Syntax error in code"],
                "techniques": ["Fix syntax first"],
                "priority": "high"
            }
        
        # Get issues from static analysis
        static_issues = analysis.get("issues", [])
        
        # Determine techniques based on issues
        techniques = []
        
        for issue in static_issues:
            if "c_style_loop" in issue.get("type", ""):
                if "use_list_comprehension" not in techniques:
                    techniques.append("use_list_comprehension")
            if "long_method" in issue.get("type", ""):
                if "extract_method" not in techniques:
                    techniques.append("extract_method")
        
        # Add default techniques if none found
        if not techniques:
            techniques = ["use_list_comprehension", "extract_method"]
        
        return {
            "issues": static_issues,
            "techniques": techniques,
            "priority": "medium"
        }
    




   
   