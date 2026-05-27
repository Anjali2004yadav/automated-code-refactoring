from flask import Flask, render_template, request, jsonify
import sys
import os
from datetime import datetime

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import components
try:
    from core.syntax_checker import SyntaxChecker
    PYTHON_CHECKER_AVAILABLE = True
    python_checker = SyntaxChecker()
    print("✅ Python syntax checker loaded")
except Exception as e:
    PYTHON_CHECKER_AVAILABLE = False
    python_checker = None
    print(f"⚠️ Python syntax checker not available: {e}")

try:
    from core.java_syntax_checker import JavaSyntaxChecker
    JAVA_CHECKER_AVAILABLE = True
    java_checker = JavaSyntaxChecker()
    print("✅ Java syntax checker loaded")
except Exception as e:
    JAVA_CHECKER_AVAILABLE = False
    java_checker = None
    print(f"⚠️ Java syntax checker not available: {e}")

try:
    from core.java_refactoring import JavaRefactorer
    JAVA_REFACTORING_AVAILABLE = True
    java_refactorer = JavaRefactorer()
    print("✅ Java refactoring loaded")
except Exception as e:
    JAVA_REFACTORING_AVAILABLE = False
    java_refactorer = None
    print(f"⚠️ Java refactoring not available: {e}")

try:
    from agents.execution_agent import ExecutionAgent
    PYTHON_REFACTORING_AVAILABLE = True
    python_refactorer = ExecutionAgent()
    print("✅ Python refactoring loaded")
except Exception as e:
    PYTHON_REFACTORING_AVAILABLE = False
    python_refactorer = None
    print(f"⚠️ Python refactoring not available: {e}")

app = Flask(__name__)
app.config['SECRET_KEY'] = 'refagent-secret-key'

# History storage
history = []
history_id = 1

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html', history=history)

@app.route('/api/status')
def api_status():
    """Get system status"""
    return jsonify({
        'success': True,
        'python_checker': PYTHON_CHECKER_AVAILABLE,
        'java_checker': JAVA_CHECKER_AVAILABLE,
        'python_refactoring': PYTHON_REFACTORING_AVAILABLE,
        'java_refactoring': JAVA_REFACTORING_AVAILABLE,
        'history_count': len(history)
    })

@app.route('/api/check', methods=['POST'])
def api_check_syntax():
    """Check syntax for Python or Java code"""
    global history_id
    
    try:
        data = request.get_json()
        if not data:
            return jsonify({'success': False, 'error': 'No data provided'}), 400
        
        code = data.get('code', '').strip()
        language = data.get('language', 'python')
        
        if not code:
            return jsonify({'success': False, 'error': 'No code provided'}), 400
        
        # Choose checker based on language
        if language == 'java':
            if not JAVA_CHECKER_AVAILABLE or not java_checker:
                return jsonify({
                    'success': True,
                    'result': {
                        'has_error': True,
                        'message': 'Java compiler not available',
                        'explanation': 'Please install JDK and add javac to PATH'
                    }
                })
            
            result = java_checker.check_syntax(code)
        else:
            if not PYTHON_CHECKER_AVAILABLE or not python_checker:
                # Fallback Python check
                try:
                    compile(code, '<string>', 'exec')
                    result = {
                        'has_error': False,
                        'message': 'No syntax errors found!'
                    }
                except SyntaxError as e:
                    result = {
                        'has_error': True,
                        'message': str(e),
                        'line': e.lineno,
                        'explanation': 'Syntax error in code'
                    }
            else:
                result = python_checker.check_syntax(code)
        
        # Add to history
        history.append({
            'id': history_id,
            'timestamp': datetime.now().strftime('%H:%M:%S'),
            'code': code,
            'language': language,
            'has_error': result.get('has_error', False),
            'result': result
        })
        history_id += 1
        
        # Keep only last 50 history items
        if len(history) > 50:
            history.pop(0)
        
        return jsonify({
            'success': True,
            'result': result
        })
        
    except Exception as e:
        print(f"Error in check_syntax: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/refactor', methods=['POST'])
def api_refactor():
    """Refactor Python or Java code"""
    global history_id
    
    try:
        data = request.get_json()
        if not data:
            return jsonify({'success': False, 'error': 'No data provided'}), 400
        
        code = data.get('code', '').strip()
        language = data.get('language', 'python')
        
        if not code:
            return jsonify({'success': False, 'error': 'No code provided'}), 400
        
        # Apply refactoring based on language
        if language == 'java':
            if not JAVA_REFACTORING_AVAILABLE or not java_refactorer:
                refactored = code
                issues = ['Java refactoring not available']
                techniques = []
            else:
                result = java_refactorer.refactor(code)
                refactored = result.get('code', code)
                issues = result.get('issues', [])
                techniques = result.get('techniques', [])
        else:
            if not PYTHON_REFACTORING_AVAILABLE or not python_refactorer:
                refactored = code
                issues = ['Python refactoring not available']
                techniques = []
            else:
                result = python_refactorer.execute_refactoring(code, {})
                refactored = result.get('code', code)
                issues = []
                techniques = []
        
        # Add to history
        history.append({
            'id': history_id,
            'timestamp': datetime.now().strftime('%H:%M:%S'),
            'code': code,
            'refactored': refactored,
            'language': language,
            'has_error': False,
            'type': 'refactor'
        })
        history_id += 1
        
        if len(history) > 50:
            history.pop(0)
        
        return jsonify({
            'success': True,
            'refactored': refactored,
            'issues': issues,
            'techniques': techniques
        })
        
    except Exception as e:
        print(f"Error in refactor: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/history')
def api_get_history():
    """Get all history entries"""
    return jsonify({'success': True, 'history': history})

@app.route('/api/history/<int:history_id>')
def api_get_history_item(history_id):
    """Get specific history entry"""
    for entry in history:
        if entry.get('id') == history_id:
            return jsonify({'success': True, 'entry': entry})
    
    return jsonify({'success': False, 'error': 'Not found'}), 404

@app.route('/api/history/clear', methods=['POST'])
def api_clear_history():
    """Clear all history"""
    global history, history_id
    history = []
    history_id = 1
    return jsonify({'success': True})

if __name__ == '__main__':
    print("\n" + "="*60)
    print(" REFAGENT - RUNNING")
    print("="*60)
    print("\n✅ Python syntax checker:", "Ready" if PYTHON_CHECKER_AVAILABLE else "Not available")
    print("✅ Java syntax checker:   ", "Ready" if JAVA_CHECKER_AVAILABLE else "Not available")
    print("✅ Python refactoring:    ", "Ready" if PYTHON_REFACTORING_AVAILABLE else "Not available")
    print("✅ Java refactoring:       ", "Ready" if JAVA_REFACTORING_AVAILABLE else "Not available")
    print("\n📍 Open http://127.0.0.1:5000")
    print("="*60 + "\n")
    app.run(debug=True, port=5000)