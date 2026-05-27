"""
Java Refactoring Module - Complete Java code refactoring
"""

import re

class JavaRefactorer:
    """Complete Java code refactorer"""
    
    def __init__(self):
        self.refactorings_applied = []
        self.issues_found = []
        
    def refactor(self, code: str) -> dict:
        """
        Apply refactorings to Java code
        
        Args:
            code: Java code string
            
        Returns:
            dict with refactored code and details
        """
        original = code
        refactored = code
        self.refactorings_applied = []
        self.issues_found = []
        
        try:
            # Apply refactorings in sequence
            refactored = self._fix_enhanced_for_variable(refactored)
            refactored = self._fix_type_mismatches(refactored)
            refactored = self._add_diamond_operator(refactored)
            refactored = self._add_generics(refactored)
            refactored = self._use_string_builder(refactored)
            refactored = self._add_missing_braces(refactored)
            refactored = self._convert_to_enhanced_for(refactored)
            refactored = self._fix_constructor_calls(refactored)
            refactored = self._fix_switch_statements(refactored)
            refactored = self._fix_variable_names(refactored)
            
            # Check if any changes were made
            if refactored == original:
                self.issues_found.append("Code is already well-formatted")
            
            return {
                'success': True,
                'code': refactored,
                'issues': self.issues_found,
                'techniques': self.refactorings_applied,
                'message': f"Applied {len(self.refactorings_applied)} refactorings"
            }
            
        except Exception as e:
            return {
                'success': False,
                'code': original,
                'issues': [f"Error: {str(e)}"],
                'techniques': [],
                'message': f"Refactoring failed: {str(e)}"
            }
    
    def _fix_enhanced_for_variable(self, code: str) -> str:
        """Fix enhanced for loops to use the loop variable correctly"""
        lines = code.split('\n')
        changes_made = False
        
        i = 0
        while i < len(lines):
            line = lines[i]
            
            if 'for' in line and '(' in line and ':' in line and ')' in line:
                var_match = re.search(r'for\s*\(\s*\w+\s+(\w+)\s*:', line)
                if var_match:
                    var_name = var_match.group(1)
                    collection_match = re.search(r':\s*(\w+)\s*\)', line)
                    
                    if collection_match:
                        collection_name = collection_match.group(1)
                        
                        j = i + 1
                        brace_count = 1
                        while j < len(lines) and brace_count > 0:
                            current_line = lines[j]
                            brace_count += current_line.count('{') - current_line.count('}')
                            
                            if '.get(' in current_line:
                                new_line = re.sub(r'\.get\(\s*i\s*\)', '', current_line)
                                new_line = new_line.replace(collection_name, var_name)
                                if new_line != current_line:
                                    lines[j] = new_line
                                    changes_made = True
                            
                            dot_pattern = collection_name + r'\.' + var_name
                            if re.search(dot_pattern, current_line):
                                lines[j] = re.sub(dot_pattern, var_name, current_line)
                                changes_made = True
                            
                            j += 1
                        i = j
                    else:
                        i += 1
                else:
                    i += 1
            else:
                i += 1
        
        if changes_made:
            self.refactorings_applied.append("fix_enhanced_for")
            self.issues_found.append("Fixed enhanced for loop variable usage")
        
        return '\n'.join(lines)
    
    def _fix_type_mismatches(self, code: str) -> str:
        """Fix common type mismatches like int = String, String = int"""
        lines = code.split('\n')
        changes_made = False
        
        for i, line in enumerate(lines):
            # int x = "123" -> int x = 123
            if 'int ' in line and '"' in line and '=' in line:
                match = re.search(r'int\s+(\w+)\s*=\s*"(\d+)"', line)
                if match:
                    var = match.group(1)
                    val = match.group(2)
                    indent = re.match(r'^\s*', line).group(0)
                    lines[i] = f'{indent}int {var} = {val};'
                    changes_made = True
            
            # String y = 123 -> String y = "123"
            elif 'String ' in line and '=' in line and not '"' in line:
                match = re.search(r'String\s+(\w+)\s*=\s*(\d+)', line)
                if match:
                    var = match.group(1)
                    val = match.group(2)
                    indent = re.match(r'^\s*', line).group(0)
                    lines[i] = f'{indent}String {var} = "{val}";'
                    changes_made = True
            
            # double z = "3.14" -> double z = 3.14
            elif 'double ' in line and '"' in line and '=' in line:
                match = re.search(r'double\s+(\w+)\s*=\s*"([\d.]+)"', line)
                if match:
                    var = match.group(1)
                    val = match.group(2)
                    indent = re.match(r'^\s*', line).group(0)
                    lines[i] = f'{indent}double {var} = {val};'
                    changes_made = True
            
            # boolean flag = "true" -> boolean flag = true
            elif 'boolean ' in line and '"' in line and '=' in line:
                match = re.search(r'boolean\s+(\w+)\s*=\s*"(true|false)"', line)
                if match:
                    var = match.group(1)
                    val = match.group(2)
                    indent = re.match(r'^\s*', line).group(0)
                    lines[i] = f'{indent}boolean {var} = {val};'
                    changes_made = True
        
        if changes_made:
            self.refactorings_applied.append("fix_type_mismatches")
            self.issues_found.append("Fixed type mismatches")
        
        return '\n'.join(lines)
    
    def _add_diamond_operator(self, code: str) -> str:
        """Add diamond operator <> where applicable"""
        lines = code.split('\n')
        changes_made = False
        
        for i, line in enumerate(lines):
            if 'new ArrayList<' in line:
                new_line = re.sub(r'new\s+ArrayList<[^>]+>\(\)', 'new ArrayList<>()', line)
                if new_line != line:
                    lines[i] = new_line
                    changes_made = True
            
            if 'new HashMap<' in line:
                new_line = re.sub(r'new\s+HashMap<[^>]+>\(\)', 'new HashMap<>()', line)
                if new_line != line:
                    lines[i] = new_line
                    changes_made = True
            
            if 'new LinkedList<' in line:
                new_line = re.sub(r'new\s+LinkedList<[^>]+>\(\)', 'new LinkedList<>()', line)
                if new_line != line:
                    lines[i] = new_line
                    changes_made = True
        
        if changes_made:
            self.refactorings_applied.append("add_diamond")
            self.issues_found.append("Added diamond operator")
        
        return '\n'.join(lines)
    
    def _add_generics(self, code: str) -> str:
        """Add generic type parameters to raw types"""
        lines = code.split('\n')
        new_lines = []
        changes_made = False
        
        for line in lines:
            new_line = line
            
            # Fix List declarations
            if 'List list' in line:
                new_line = line.replace('List list', 'List<Object> list')
                changes_made = True
            elif 'List ' in line and '=' in line and 'new ArrayList()' in line:
                parts = line.split('=')
                if len(parts) > 1:
                    var_part = parts[0].strip()
                    if var_part.startswith('List '):
                        var_name = var_part[5:].strip()
                        new_line = f'List<Object> {var_name} = new ArrayList<>();'
                        changes_made = True
            
            # Fix ArrayList instantiation
            if 'new ArrayList()' in line:
                new_line = new_line.replace('new ArrayList()', 'new ArrayList<>()')
                changes_made = True
            
            # Fix Map declarations
            if 'Map map' in line:
                new_line = line.replace('Map map', 'Map<String, Object> map')
                changes_made = True
            elif 'Map ' in line and '=' in line and 'new HashMap()' in line:
                parts = line.split('=')
                if len(parts) > 1:
                    var_part = parts[0].strip()
                    if var_part.startswith('Map '):
                        var_name = var_part[4:].strip()
                        new_line = f'Map<String, Object> {var_name} = new HashMap<>();'
                        changes_made = True
            
            # Fix HashMap instantiation
            if 'new HashMap()' in line:
                new_line = new_line.replace('new HashMap()', 'new HashMap<>()')
                changes_made = True
            
            new_lines.append(new_line)
        
        if changes_made:
            self.refactorings_applied.append("add_generics")
            self.issues_found.append("Added generics to raw types")
        
        return '\n'.join(new_lines)
    
    def _use_string_builder(self, code: str) -> str:
        """Replace string concatenation with StringBuilder"""
        lines = code.split('\n')
        new_lines = []
        changes_made = False
        
        in_loop = False
        loop_var = ""
        
        for i, line in enumerate(lines):
            new_line = line
            
            # Detect for loop
            if 'for' in line and '(' in line and ')' in line and '{' in line:
                in_loop = True
            
            # Find String declaration
            if 'String ' in line and '= ""' in line:
                var_match = re.search(r'String\s+(\w+)\s*=\s*"";', line)
                if var_match:
                    var_name = var_match.group(1)
                    new_line = line.replace(f'String {var_name} = "";', f'StringBuilder {var_name} = new StringBuilder();')
                    changes_made = True
            
            # Find concatenation in loop
            if in_loop and '.append(' not in line and '+=' in line:
                var_match = re.search(r'(\w+)\s*\+=\s*([^;]+);', line)
                if var_match:
                    var_name = var_match.group(1)
                    value = var_match.group(2)
                    new_line = line.replace(f'{var_name} += {value};', f'{var_name}.append({value});')
                    changes_made = True
            
            # Find return statement
            if 'return ' in line and ';' in line and 'toString' not in line:
                var_match = re.search(r'return\s+(\w+);', line)
                if var_match:
                    var_name = var_match.group(1)
                    new_line = line.replace(f'return {var_name};', f'return {var_name}.toString();')
                    changes_made = True
            
            # Detect end of loop
            if '}' in line and in_loop:
                in_loop = False
            
            new_lines.append(new_line)
        
        if changes_made:
            self.refactorings_applied.append("use_string_builder")
            self.issues_found.append("Used StringBuilder")
        
        return '\n'.join(new_lines)
    
    def _add_missing_braces(self, code: str) -> str:
        """Add braces to if, for, while statements without braces"""
        lines = code.split('\n')
        refactored = []
        i = 0
        brace_added = False
        
        while i < len(lines):
            line = lines[i]
            refactored.append(line)
            
            if re.search(r'(if|for|while)\s*\([^)]*\)\s*$', line.strip()):
                j = i + 1
                while j < len(lines) and not lines[j].strip():
                    j += 1
                
                if j < len(lines) and not lines[j].strip().startswith('{'):
                    indent = re.match(r'^\s*', line).group(0)
                    refactored.append(indent + '    {')
                    next_line = lines[j].strip()
                    refactored.append(indent + '        ' + next_line)
                    i = j
                    refactored.append(indent + '    }')
                    brace_added = True
            i += 1
        
        if brace_added:
            self.refactorings_applied.append("add_missing_braces")
            self.issues_found.append("Added missing braces")
        
        return '\n'.join(refactored)
    
    def _convert_to_enhanced_for(self, code: str) -> str:
        """Convert C-style for loops to enhanced for"""
        # Pattern for array iteration
        array_pattern = r'for\s*\(\s*int\s+\w+\s*=\s*0\s*;\s*\w+\s*<\s*(\w+)\.length\s*;\s*\w+\+\+\s*\)'
        code = re.sub(array_pattern, r'for (var element : \1)', code)
        
        # Pattern for Collection iteration
        collection_pattern = r'for\s*\(\s*int\s+\w+\s*=\s*0\s*;\s*\w+\s*<\s*(\w+)\.size\(\)\s*;\s*\w+\+\+\s*\)'
        code = re.sub(collection_pattern, r'for (var element : \1)', code)
        
        return code
    
    def _fix_constructor_calls(self, code: str) -> str:
        """Fix constructor calls with String arguments where numbers are expected"""
        lines = code.split('\n')
        changes_made = False
        
        for i, line in enumerate(lines):
            # new Class("123") -> new Class(123)
            match = re.search(r'new\s+(\w+)\s*\(\s*"(\d+(?:\.\d+)?)"\s*\)', line)
            if match:
                class_name = match.group(1)
                value = match.group(2)
                indent = re.match(r'^\s*', line).group(0)
                lines[i] = f'{indent}new {class_name}({value})'
                changes_made = True
            
            # new Class("123", "456") -> new Class(123, 456)
            match = re.search(r'new\s+(\w+)\s*\(\s*"(\d+)"\s*,\s*"(\d+)"\s*\)', line)
            if match:
                class_name = match.group(1)
                val1 = match.group(2)
                val2 = match.group(3)
                indent = re.match(r'^\s*', line).group(0)
                lines[i] = f'{indent}new {class_name}({val1}, {val2})'
                changes_made = True
        
        if changes_made:
            self.refactorings_applied.append("fix_constructor_calls")
            self.issues_found.append("Fixed constructor calls with string arguments")
        
        return '\n'.join(lines)
    
    def _fix_switch_statements(self, code: str) -> str:
        """Fix switch statements with string cases"""
        lines = code.split('\n')
        changes_made = False
        
        for i, line in enumerate(lines):
            if 'case' in line and '"' in line:
                new_line = re.sub(r'case\s+"(\d+)"', r'case \1', line)
                if new_line != line:
                    lines[i] = new_line
                    changes_made = True
        
        if changes_made:
            self.refactorings_applied.append("fix_switch")
            self.issues_found.append("Fixed switch statements with string cases")
        
        return '\n'.join(lines)
    
    def _fix_variable_names(self, code: str) -> str:
        """Fix variable name mismatches in conditionals"""
        lines = code.split('\n')
        changes_made = False
        
        # Find parameter names
        params = []
        for line in lines:
            if '(' in line and 'List<' in line:
                m = re.search(r'List<[^>]+>\s+(\w+)', line)
                if m:
                    params.append(m.group(1))
        
        # Fix if conditions using wrong names
        for i, line in enumerate(lines):
            if 'if' in line and '(' in line:
                for p in params:
                    if 'list' in line and p not in line:
                        new_line = line.replace('list', p)
                        if new_line != line:
                            lines[i] = new_line
                            changes_made = True
        
        if changes_made:
            self.refactorings_applied.append("fix_variable_names")
            self.issues_found.append("Fixed variable names")
        
        return '\n'.join(lines)