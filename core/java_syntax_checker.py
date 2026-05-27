"""
Java Syntax Checker Module - Detects Java syntax errors
"""

import subprocess
import tempfile
import os
import re

class JavaSyntaxChecker:
    """Check Java code for syntax errors using javac"""
    
    def check_syntax(self, code: str) -> dict:
        """
        Check Java code for syntax errors
        
        Args:
            code: Java code string
            
        Returns:
            dict with error details
        """
        # Create temporary file
        with tempfile.NamedTemporaryFile(mode='w', suffix='.java', delete=False) as f:
            if 'public class' in code:
                code = code.replace('public class', 'class')
            f.write(code)
            temp_file = f.name
        
        try:
            result = subprocess.run(
                ['javac', temp_file],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if result.returncode == 0:
                return {
                    "has_error": False,
                    "message": "No syntax errors found!"
                }
            else:
                return self._parse_error(result.stderr, code)
                
        except subprocess.TimeoutExpired:
            return {
                "has_error": True,
                "message": "Compilation timed out"
            }
        except FileNotFoundError:
            return {
                "has_error": True,
                "message": "Java compiler not found"
            }
        finally:
            try:
                os.unlink(temp_file)
            except:
                pass
    
    def _parse_error(self, error_text: str, code: str) -> dict:
        """Parse javac error message"""
        lines = code.split('\n')
        
        match = re.search(r':(\d+):\s*error:\s*(.*)', error_text)
        if match:
            line_num = int(match.group(1))
            error_msg = match.group(2)
            error_line = lines[line_num - 1] if line_num <= len(lines) else ""
            
            return {
                "has_error": True,
                "message": error_msg,
                "line": line_num,
                "error_line": error_line,
                "explanation": f"Error: {error_msg}"
            }
        
        return {
            "has_error": True,
            "message": "Unknown Java error"
        }