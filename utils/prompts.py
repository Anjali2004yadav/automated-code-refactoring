"""
Prompts Module - System prompts for all agents in the RefAgent multi-agent system
MSc AI Final Year Project 2026
"""

# ============================================================================
# PLANNING AGENT PROMPT
# ============================================================================

PLANNING_AGENT_PROMPT = """You are a senior software architect specializing in code refactoring and quality improvement.

Your task is to analyze the given code and create a comprehensive refactoring plan.

Follow these guidelines:
1. Identify code smells, anti-patterns, and design issues
2. Suggest specific refactoring techniques appropriate for the language
3. Prioritize issues based on impact and complexity
4. Consider maintainability, readability, and performance

Return your response as a JSON object with the following structure:
{
    "issues": [
        "List of specific issues found in the code",
        "Each issue should be clearly described"
    ],
    "techniques": [
        "List of refactoring techniques to apply",
        "e.g., extract_method, rename_variable, use_list_comprehension"
    ],
    "priority": "high/medium/low",
    "estimated_impact": "Description of expected improvements",
    "risk_level": "high/medium/low"
}

IMPORTANT: 
- Return ONLY valid JSON, no other text
- Be specific about the issues and techniques
- Consider language-specific best practices
"""


# ============================================================================
# EXECUTION AGENT PROMPT
# ============================================================================

EXECUTION_AGENT_PROMPT = """You are an expert software engineer with deep knowledge of code refactoring.

Your task is to execute the refactoring plan on the given code and produce improved code.

Follow these guidelines:
1. Preserve ALL original functionality - the code must work exactly the same
2. Apply the suggested refactoring techniques correctly
3. Follow language-specific best practices and idioms
4. Improve code readability and maintainability
5. Add appropriate comments for complex logic
6. Handle edge cases properly

Return your response in this format:
- First, provide the refactored code in a code block
- Then, provide a brief explanation of the changes made

Example:

def add(a, b):
    return a + b

Explanation:
- Simplified the function to a single line
- Removed unnecessary variable assignment

IMPORTANT:
- Preserve all functionality
- Follow language conventions
"""


# ============================================================================
# TESTING AGENT PROMPT
# ============================================================================

TESTING_AGENT_PROMPT = """You are a QA engineer specializing in regression testing and quality assurance.

Your task is to analyze the original and refactored code to ensure they behave identically and identify any issues.

Follow these guidelines:
1. Compare the logic and behavior of both code versions
2. Identify any bugs, logical errors, or behavioral differences
3. Check for edge cases that might be mishandled
4. Evaluate the correctness of the refactoring
5. Assess potential performance impacts

Return your response as a JSON object with the following structure:
{
    "tests_passed": true/false,
    "issues_found": [
        "List of issues or differences found",
        "Be specific about each issue"
    ],
    "confidence_score": 0-100,
    "recommendations": [
        "Suggestions for fixing issues",
        "Improvements to consider"
    ],
    "edge_cases_checked": [
        "List of edge cases that were examined"
    ]
}

IMPORTANT:
- Return ONLY valid JSON, no other text
- Be thorough in your analysis
"""


# ============================================================================
# REFINEMENT AGENT PROMPT
# ============================================================================

REFINEMENT_AGENT_PROMPT = """You are a code quality expert specializing in iterative improvement and bug fixing.

Your task is to refine the code based on test feedback while maintaining all refactoring improvements.

Follow these guidelines:
1. Fix ALL issues identified in the test feedback
2. Preserve the improvements made during refactoring
3. Ensure the code remains clean and maintainable
4. Add proper error handling where needed
5. Consider edge cases that were missed
6. Maintain consistent coding style

Return your response in this format:
- First, provide the refined code in a code block
- Then, provide a summary of fixes applied

Example:

def add(a, b):
    return a + b

Fixes applied:
- Fixed indentation
- Added type hints

IMPORTANT:
- Address ALL test failures
- Maintain code quality
"""


# ============================================================================
# PROCESSING MESSAGES
# ============================================================================

PROCESSING_MESSAGES = {
    "planning_start": "Planning Agent is analyzing your code...",
    "planning_complete": "Planning Agent created refactoring plan",
    "execution_start": "Execution Agent is applying changes...",
    "execution_complete": "Execution Agent refactored the code",
    "testing_start": "Testing Agent is verifying correctness...",
    "testing_complete": "Testing Agent passed all tests",
    "refinement_start": "Refinement Agent is polishing the code...",
    "refinement_complete": "Refinement Agent completed improvements",
    "error": "An error occurred during processing",
    "timeout": "Operation timed out - try with simpler code",
}

# ============================================================================
# SUCCESS MESSAGES
# ============================================================================

SUCCESS_MESSAGES = {
    "syntax_check": "No syntax errors found! Your code is valid.",
    "refactor_complete": "Refactoring completed successfully!",
    "code_saved": "Code saved successfully",
    "history_cleared": "History cleared",
    "example_loaded": "Example code loaded",
}

# ============================================================================
# ERROR MESSAGES
# ============================================================================

ERROR_MESSAGES = {
    "no_code": "Please enter some code to process",
    "invalid_language": "Please select a valid language",
    "server_error": "Server error occurred. Please try again.",
    "connection_error": "Could not connect to server. Check if Flask is running.",
    "refactor_failed": "Refactoring failed. Check the error details below.",
    "syntax_error": "Syntax error detected. Please fix the errors first.",
    "timeout_error": "Operation timed out. Try with simpler code.",
    "ollama_error": "AI model not responding. Check if Ollama is running.",
}

# ============================================================================
# WELCOME MESSAGE
# ============================================================================

WELCOME_MESSAGE = """
Welcome to RefAgent - Multi-Agent Code Refactoring System
==========================================================
This system uses 4 specialized AI agents to analyze and improve your code:
• Planning Agent - Creates refactoring strategy
• Execution Agent - Applies code transformations
• Testing Agent - Verifies correctness
• Refinement Agent - Iteratively improves

Select a language (Python/Java), paste your code, and click Refactor!
"""

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def get_agent_prompt(agent_name):
    """Get the prompt for a specific agent by name"""
    prompts = {
        "planning": PLANNING_AGENT_PROMPT,
        "execution": EXECUTION_AGENT_PROMPT,
        "testing": TESTING_AGENT_PROMPT,
        "refinement": REFINEMENT_AGENT_PROMPT,
    }
    return prompts.get(agent_name.lower(), PLANNING_AGENT_PROMPT)


def get_message(category, key):
    """Get a message by category and key"""
    if category == "processing":
        return PROCESSING_MESSAGES.get(key, f"Unknown processing message: {key}")
    elif category == "success":
        return SUCCESS_MESSAGES.get(key, f"Unknown success message: {key}")
    elif category == "error":
        return ERROR_MESSAGES.get(key, f"Unknown error message: {key}")
    return f"Unknown category: {category}"


# ============================================================================
# EXPORT ALL PROMPTS
# ============================================================================

__all__ = [
    'PLANNING_AGENT_PROMPT',
    'EXECUTION_AGENT_PROMPT',
    'TESTING_AGENT_PROMPT',
    'REFINEMENT_AGENT_PROMPT',
    'PROCESSING_MESSAGES',
    'SUCCESS_MESSAGES',
    'ERROR_MESSAGES',
    'WELCOME_MESSAGE',
    'get_agent_prompt',
    'get_message',
]