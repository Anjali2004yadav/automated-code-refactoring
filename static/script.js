// Global variables
let lastResult = null;
let lastLanguage = 'python';
let currentHistory = [];
let totalChecks = 0;
let totalErrors = 0;
let totalProcessingTime = 0;

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    console.log('RefAgent UI Initialized');
    
    // Setup code editor
    const codeInput = document.getElementById('code-input');
    if (codeInput) {
        codeInput.addEventListener('input', updateCodeStats);
        codeInput.addEventListener('keydown', (e) => {
            if (e.ctrlKey && e.key === 'Enter') {
                e.preventDefault();
                checkSyntax();
            }
        });
    }
    
    // Language selector
    const languageSelect = document.getElementById('language');
    if (languageSelect) {
        languageSelect.addEventListener('change', (e) => {
            lastLanguage = e.target.value;
            updatePlaceholder();
        });
    }
    
    // Initial setup
    updatePlaceholder();
    updateCodeStats();
    loadHistory();
    getSystemStatus();
});

// Update placeholder based on language
function updatePlaceholder() {
    const lang = document.getElementById('language')?.value || 'python';
    const textarea = document.getElementById('code-input');
    if (!textarea) return;
    
    if (lang === 'python') {
        textarea.placeholder = '# Write Python code here...\ndef hello():\n    print("Hello World")';
    } else {
        textarea.placeholder = '// Write Java code here...\npublic class Main {\n    public static void main(String[] args) {\n        System.out.println("Hello World");\n    }\n}';
    }
}

// Update code statistics
function updateCodeStats() {
    const code = document.getElementById('code-input')?.value || '';
    const lines = code.split('\n').length;
    const chars = code.length;
    
    const lineCount = document.getElementById('line-count');
    const charCount = document.getElementById('char-count');
    
    if (lineCount) lineCount.textContent = lines;
    if (charCount) charCount.textContent = chars;
}

// Get system status
async function getSystemStatus() {
    try {
        const response = await fetch('/api/status');
        const data = await response.json();
        
        if (data.success) {
            console.log('System Status:', data);
        }
    } catch (error) {
        console.error('Failed to get status:', error);
    }
}

// Show notification
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 20px;
        background: ${type === 'error' ? '#f44336' : type === 'success' ? '#4caf50' : '#2196f3'};
        color: white;
        border-radius: 5px;
        z-index: 9999;
        animation: slideIn 0.3s ease;
    `;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.remove();
    }, 3000);
}

// Display result
function displayResult(result, language) {
    const card = document.getElementById('result-card');
    const title = document.getElementById('result-title');
    const content = document.getElementById('result-content');
    
    if (!card || !content) return;
    
    const langName = language === 'python' ? 'Python' : 'Java';
    
    if (result && result.has_error) {
        card.className = 'result-card error';
        card.style.display = 'block';
        if (title) title.textContent = `❌ ${langName} Syntax Error`;
        
        let html = `<p><strong>Error:</strong> ${escapeHtml(result.message || 'Unknown error')}</p>`;
        
        if (result.line) {
            html += `<p><strong>Line:</strong> ${result.line}</p>`;
        }
        
        if (result.explanation) {
            html += `<p><strong>Explanation:</strong> ${escapeHtml(result.explanation)}</p>`;
        }
        
        content.innerHTML = html;
    } else {
        card.className = 'result-card success';
        card.style.display = 'block';
        if (title) title.textContent = `✅ ${langName} - No Errors`;
        content.innerHTML = '<p>Your code syntax is correct!</p>';
    }
}

// Close result
function closeResult() {
    const card = document.getElementById('result-card');
    if (card) card.style.display = 'none';
}

// Escape HTML
function escapeHtml(text) {
    if (!text) return '';
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// Update statistics
function updateStats() {
    const checks = document.getElementById('total-checks');
    const errors = document.getElementById('total-errors');
    const rate = document.getElementById('success-rate');
    const avgTime = document.getElementById('avg-time');
    
    if (checks) checks.textContent = currentHistory.length;
    
    const errorCount = currentHistory.filter(e => e.has_error).length;
    if (errors) errors.textContent = errorCount;
    
    const successRate = currentHistory.length > 0 
        ? Math.round(((currentHistory.length - errorCount) / currentHistory.length) * 100)
        : 0;
    if (rate) rate.textContent = successRate + '%';
    
    if (avgTime) avgTime.textContent = '0ms';
}

// Check syntax
async function checkSyntax() {
    const code = document.getElementById('code-input')?.value || '';
    const language = document.getElementById('language')?.value || 'python';
    
    if (!code.trim()) {
        showNotification('Please enter some code!', 'error');
        return;
    }
    
    closeResult();
    
    try {
        const response = await fetch('/api/check', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ code, language })
        });
        
        const data = await response.json();
        
        if (data.success) {
            lastResult = data.result;
            lastLanguage = language;
            displayResult(data.result, language);
            
            if (data.result && data.result.has_error) {
                showNotification('Syntax error found!', 'error');
            } else {
                showNotification('No syntax errors!', 'success');
            }
            
            totalChecks++;
            if (data.result && data.result.has_error) totalErrors++;
            
            await loadHistory();
            updateStats();
        } else {
            showNotification('Error: ' + (data.error || 'Unknown error'), 'error');
        }
        
    } catch (error) {
        showNotification('Error: ' + error.message, 'error');
    }
}

// Refactor code
async function refactorCode() {
    const code = document.getElementById('code-input')?.value || '';
    const language = document.getElementById('language')?.value || 'python';
    
    if (!code.trim()) {
        showNotification('Please enter some code!', 'error');
        return;
    }
    
    closeResult();
    
    try {
        const response = await fetch('/api/refactor', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ 
                code: code,
                language: language 
            })
        });
        
        const data = await response.json();
        console.log('Refactor response:', data);
        
        if (response.ok && data.success) {
            document.getElementById('refactored-output').textContent = data.refactored || '';
            showNotification('Code refactored successfully!', 'success');
            
            if (data.issues && data.issues.length > 0) {
                console.log('Issues fixed:', data.issues);
            }
        } else {
            showNotification('Error: ' + (data.error || 'Unknown error'), 'error');
        }
        
        totalChecks++;
        await loadHistory();
        updateStats();
        
    } catch (error) {
        showNotification('Error: ' + error.message, 'error');
    }
}

// Load history
async function loadHistory() {
    try {
        const response = await fetch('/api/history');
        const data = await response.json();
        
        if (data.success) {
            currentHistory = data.history || [];
            renderHistory();
            updateStats();
        }
    } catch (error) {
        console.error('Failed to load history:', error);
    }
}

// Render history
function renderHistory() {
    const historyList = document.getElementById('history-list');
    if (!historyList) return;
    
    if (currentHistory.length === 0) {
        historyList.innerHTML = '<div class="history-empty"><i class="fas fa-inbox"></i><p>No history yet</p></div>';
        return;
    }
    
    let html = '';
    currentHistory.slice().reverse().forEach(entry => {
        const icon = entry.language === 'java' ? '☕' : '🐍';
        const status = entry.has_error ? '❌' : '✅';
        
        html += `
            <div class="history-item" onclick="loadHistoryEntry(${entry.id})">
                <span class="history-icon">${icon}</span>
                <span class="history-time">${entry.timestamp || ''}</span>
                <span class="history-status">${status}</span>
            </div>
        `;
    });
    
    historyList.innerHTML = html;
}

// Load history entry
async function loadHistoryEntry(id) {
    try {
        const response = await fetch(`/api/history/${id}`);
        const data = await response.json();
        
        if (data.success && data.entry) {
            document.getElementById('code-input').value = data.entry.code || '';
            document.getElementById('language').value = data.entry.language || 'python';
            updateCodeStats();
            updatePlaceholder();
            
            if (data.entry.result) {
                displayResult(data.entry.result, data.entry.language);
            }
            
            showNotification('History entry loaded', 'success');
        } else {
            showNotification('History entry not found', 'error');
        }
    } catch (error) {
        showNotification('Failed to load history', 'error');
    }
}

// Clear history
async function clearHistory() {
    if (confirm('Clear all history?')) {
        try {
            await fetch('/api/history/clear', { method: 'POST' });
            currentHistory = [];
            renderHistory();
            updateStats();
            showNotification('History cleared', 'success');
        } catch (error) {
            showNotification('Failed to clear history', 'error');
        }
    }
}

// Clear code
function clearCode() {
    document.getElementById('code-input').value = '';
    document.getElementById('refactored-output').textContent = '';
    updateCodeStats();
    closeResult();
    showNotification('Editor cleared', 'info');
}

// Format code
function formatCode() {
    const code = document.getElementById('code-input')?.value || '';
    const lines = code.split('\n').filter(line => line.trim());
    document.getElementById('code-input').value = lines.join('\n');
    updateCodeStats();
    showNotification('Code formatted', 'success');
}

// Copy refactored code
function copyRefactored() {
    const code = document.getElementById('refactored-output')?.textContent;
    if (!code) {
        showNotification('No code to copy', 'error');
        return;
    }
    
    navigator.clipboard.writeText(code).then(() => {
        showNotification('Code copied to clipboard!', 'success');
    }).catch(() => {
        showNotification('Failed to copy code', 'error');
    });
}

// Download refactored code
function downloadRefactored() {
    const code = document.getElementById('refactored-output')?.textContent;
    if (!code) {
        showNotification('No code to download', 'error');
        return;
    }
    
    const blob = new Blob([code], { type: 'text/plain' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'refactored.txt';
    a.click();
    window.URL.revokeObjectURL(url);
    showNotification('Code downloaded', 'success');
}

// Load Python example
function loadPythonExample() {
    const example = `def get_even_numbers(numbers):
    result = []
    for i in range(len(numbers)):
        if numbers[i] % 2 == 0:
            result.append(numbers[i])
    return result

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = get_even_numbers(numbers)
print(evens)`;
    
    document.getElementById('code-input').value = example;
    document.getElementById('language').value = 'python';
    updateCodeStats();
    updatePlaceholder();
    closeResult();
    showNotification('Python example loaded', 'success');
}

// Load Java example
function loadJavaExample() {
    const example = `import java.util.*;

public class EvenNumbers {
    public List<Integer> getEvenNumbers(List<Integer> numbers) {
        List<Integer> result = new ArrayList<Integer>();
        for (int i = 0; i < numbers.size(); i++) {
            if (numbers.get(i) % 2 == 0) {
                result.add(numbers.get(i));
            }
        }
        return result;
    }
    
    public static void main(String[] args) {
        EvenNumbers obj = new EvenNumbers();
        List<Integer> nums = Arrays.asList(1, 2, 3, 4, 5, 6, 7, 8, 9, 10);
        System.out.println(obj.getEvenNumbers(nums));
    }
}`;
    
    document.getElementById('code-input').value = example;
    document.getElementById('language').value = 'java';
    updateCodeStats();
    updatePlaceholder();
    closeResult();
    showNotification('Java example loaded', 'success');
}

// Add CSS for animations
const style = document.createElement('style');
style.textContent = `
@keyframes slideIn {
    from {
        transform: translateX(100%);
        opacity: 0;
    }
    to {
        transform: translateX(0);
        opacity: 1;
    }
}

.notification {
    animation: slideIn 0.3s ease;
}

.history-item {
    cursor: pointer;
    padding: 10px;
    margin: 5px 0;
    border: 1px solid #ddd;
    border-radius: 5px;
    display: flex;
    gap: 10px;
    align-items: center;
}

.history-item:hover {
    background-color: #f5f5f5;
}

.history-empty {
    text-align: center;
    padding: 30px;
    color: #999;
}

.history-empty i {
    font-size: 2rem;
    margin-bottom: 10px;
    color: #ccc;
}
`;
document.head.appendChild(style);