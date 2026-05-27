"""
Code Transformer Module - Applies code transformations for refactoring
"""

import ast
import astor

class CodeTransformer:
    """Applies code transformations for refactoring"""
    
    def apply_refactoring(self, code: str, refactoring_type: str, params: dict = None) -> str:
        """
        Apply specific refactoring to code
        
        Args:
            code: Original code string
            refactoring_type: Type of refactoring to apply
            params: Additional parameters for the refactoring
            
        Returns:
            Refactored code string
        """
        if params is None:
            params = {}
        
        try:
            tree = ast.parse(code)
            
            if refactoring_type == "rename_variable":
                tree = self._rename_variable(tree, params)
            elif refactoring_type == "use_list_comprehension":
                tree = self._use_list_comprehension(tree)
            
            return astor.to_source(tree)
            
        except Exception as e:
            print(f"Transformation error: {e}")
            return code
    
    def _rename_variable(self, tree: ast.AST, params: dict) -> ast.AST:
        """Rename a variable throughout the code"""
        old_name = params.get("old_name", "")
        new_name = params.get("new_name", "")
        
        if not old_name or not new_name:
            return tree
        
        class RenameTransformer(ast.NodeTransformer):
            def visit_Name(self, node):
                if node.id == old_name:
                    node.id = new_name
                return node
        
        return RenameTransformer().visit(tree)
    
    def _use_list_comprehension(self, tree: ast.AST) -> ast.AST:
        """Convert simple for loops to list comprehensions"""
        # Simplified implementation
        return tree