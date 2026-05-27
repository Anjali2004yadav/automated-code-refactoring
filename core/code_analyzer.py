"""
Code Analyzer Module - Analyzes Python code for smells and issues
"""

import ast
from typing import Dict, Any

class CodeAnalyzer:
    """Analyzes Python code for smells and issues"""
    
    def analyze(self, code: str) -> Dict[str, Any]:
        """
        Main analysis method
        
        Args:
            code: Python code string to analyze
            
        Returns:
            dict with issues, metrics, and success status
        """
        try:
            tree = ast.parse(code)
            analyzer = PythonCodeAnalyzer()
            analyzer.visit(tree)
            
            return {
                "issues": analyzer.issues,
                "metrics": analyzer.metrics,
                "success": True,
                "issue_count": len(analyzer.issues)
            }
            
        except SyntaxError as e:
            return {
                "issues": [{
                    "type": "syntax_error", 
                    "description": str(e),
                    "line": e.lineno
                }],
                "metrics": {},
                "success": False,
                "issue_count": 1
            }
        except Exception as e:
            return {
                "issues": [{"type": "analysis_error", "description": str(e)}],
                "metrics": {},
                "success": False,
                "issue_count": 1
            }


class PythonCodeAnalyzer(ast.NodeVisitor):
    """AST visitor for Python code analysis"""
    
    def __init__(self):
        self.issues = []
        self.metrics = {
            "num_functions": 0,
            "num_classes": 0,
        }
    
    def visit_FunctionDef(self, node):
        """Analyze function definitions"""
        self.metrics["num_functions"] += 1
        
        # Check function length
        if len(node.body) > 20:
            self.issues.append({
                "type": "long_method",
                "name": node.name,
                "line": node.lineno,
                "description": f"Function '{node.name}' has {len(node.body)} statements"
            })
        
        # Check for too many arguments
        if len(node.args.args) > 5:
            self.issues.append({
                "type": "too_many_arguments",
                "name": node.name,
                "line": node.lineno,
                "description": f"Function '{node.name}' has {len(node.args.args)} parameters"
            })
        
        self.generic_visit(node)
    
    def visit_ClassDef(self, node):
        """Analyze class definitions"""
        self.metrics["num_classes"] += 1
        
        # Check class size
        if len(node.body) > 30:
            self.issues.append({
                "type": "large_class",
                "name": node.name,
                "line": node.lineno,
                "description": f"Class '{node.name}' has {len(node.body)} methods/attributes"
            })
        
        self.generic_visit(node)
    
    def visit_For(self, node):
        """Analyze for loops"""
        # Check for range(len()) pattern
        if self._is_range_len_pattern(node):
            self.issues.append({
                "type": "c_style_loop",
                "line": node.lineno,
                "description": "Using range(len()) - consider direct iteration"
            })
        
        self.generic_visit(node)
    
    def _is_range_len_pattern(self, node: ast.For) -> bool:
        """Check if for loop uses range(len()) pattern"""
        if not isinstance(node.iter, ast.Call):
            return False
        
        call = node.iter
        if not isinstance(call.func, ast.Name) or call.func.id != 'range':
            return False
        
        if not call.args:
            return False
        
        arg = call.args[0]
        return (isinstance(arg, ast.Call) and 
                isinstance(arg.func, ast.Name) and 
                arg.func.id == 'len')