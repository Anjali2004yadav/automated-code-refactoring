#!/usr/bin/env python3
"""
RefAgent: Multi-Agent Code Refactoring System
Main Orchestrator - Coordinates all four agents
MSc AI Final Year Project 2026
"""

import sys
import os
import time
import json
import argparse
from datetime import datetime
from typing import Dict, Any, Optional

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import agents
from agents.planning_agent import PlanningAgent
from agents.execution_agent import ExecutionAgent
from agents.testing_agent import TestingAgent
from agents.refinement_agent import RefinementAgent

# Import core modules
from core.code_analyzer import CodeAnalyzer
from core.test_runner import TestRunner

# Import prompts for reference
try:
    from utils.prompts import (
        PLANNING_AGENT_PROMPT,
        EXECUTION_AGENT_PROMPT,
        TESTING_AGENT_PROMPT,
        REFINEMENT_AGENT_PROMPT,
        PROCESSING_MESSAGES,
        SUCCESS_MESSAGES,
        ERROR_MESSAGES
    )
    PROMPTS_AVAILABLE = True
except ImportError:
    PROMPTS_AVAILABLE = False
    print("⚠️ Prompts module not available - using defaults")


class RefAgent:
    """
    Main RefAgent orchestrator that coordinates all four agents:
    1. Planning Agent - Analyzes code and creates refactoring plan
    2. Execution Agent - Applies refactoring to code
    3. Testing Agent - Verifies refactored code correctness
    4. Refinement Agent - Iteratively improves code based on test feedback
    """
    
    def __init__(self, model: str = "codellama:7b", verbose: bool = False):
        """
        Initialize RefAgent with all four agents
        
        Args:
            model: Ollama model to use for AI agents
            verbose: Whether to print detailed logs
        """
        self.model = model
        self.verbose = verbose
        
        # Initialize the four agents
        self.planner = PlanningAgent(model=model)
        self.executor = ExecutionAgent(model=model)
        self.tester = TestingAgent(model=model)
        self.refiner = RefinementAgent(model=model)
        
        # Initialize core components
        self.analyzer = CodeAnalyzer()
        self.test_runner = TestRunner()
        
        # Statistics tracking
        self.stats = {
            "refactorings_performed": 0,
            "total_issues_found": 0,
            "avg_refinement_iterations": 0,
            "total_processing_time": 0
        }
        
        self._log("✅ RefAgent initialized with all four agents")
    
    def _log(self, message: str, level: str = "INFO"):
        """Internal logging method"""
        if self.verbose:
            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"[{timestamp}] [{level}] {message}")
    
    def refactor(self, code: str, language: str = "python", max_iterations: int = 3) -> Dict[str, Any]:
        """
        Main refactoring pipeline
        
        Args:
            code: Source code to refactor
            language: Programming language (python or java)
            max_iterations: Maximum refinement iterations
            
        Returns:
            Dictionary with refactored code and metadata
        """
        start_time = time.time()
        original_code = code
        current_code = code
        refinement_count = 0
        
        result = {
            "success": False,
            "code": code,
            "language": language,
            "plan": None,
            "issues": [],
            "techniques": [],
            "iterations": 0,
            "processing_time": 0,
            "test_results": None,
            "error": None
        }
        
        try:
            # =================================================================
            # STEP 1: PLANNING AGENT
            # =================================================================
            self._log("🤔 Planning Agent: Analyzing code...", "PLANNING")
            
            plan = self.planner.create_plan(code)
            
            if plan.get("syntax_error"):
                self._log("❌ Syntax error detected in code", "ERROR")
                result["error"] = "Syntax error in code"
                result["issues"] = [plan.get("error", {}).get("error_message", "Unknown syntax error")]
                return result
            
            issues = plan.get("issues", [])
            techniques = plan.get("techniques", [])
            
            self._log(f"📋 Planning Agent: Found {len(issues)} issues", "PLANNING")
            if self.verbose:
                for i, issue in enumerate(issues, 1):
                    print(f"      {i}. {issue}")
                print(f"      Techniques: {', '.join(techniques)}")
            
            result["plan"] = plan
            result["issues"] = issues
            result["techniques"] = techniques
            
            # If no issues found, return original code
            if not issues:
                self._log("✅ No issues found - code is already well-structured", "SUCCESS")
                result["success"] = True
                result["code"] = code
                result["message"] = "Code is already well-structured"
                return result
            
            # =================================================================
            # STEP 2: EXECUTION AGENT
            # =================================================================
            self._log("⚙️ Execution Agent: Applying refactoring...", "EXECUTION")
            
            execution_result = self.executor.execute_refactoring(code, plan)
            current_code = execution_result.get("code", code)
            explanations = execution_result.get("explanations", [])
            
            if self.verbose and explanations:
                print("      Changes made:")
                for exp in explanations:
                    print(f"        • {exp.get('change', 'Unknown')}")
            
            # =================================================================
            # STEP 3: TESTING AGENT
            # =================================================================
            self._log("🧪 Testing Agent: Verifying refactored code...", "TESTING")
            
            test_results = self.tester.test_code(code, current_code)
            result["test_results"] = test_results
            
            tests_passed = test_results.get("tests_passed", 0)
            tests_failed = test_results.get("tests_failed", 0)
            
            self._log(f"📊 Tests: {tests_passed} passed, {tests_failed} failed", "TESTING")
            
            # If all tests passed, return success
            if test_results.get("status") == "passed":
                self._log("✅ All tests passed! Refactoring successful", "SUCCESS")
                result["success"] = True
                result["code"] = current_code
                result["iterations"] = 1
                result["processing_time"] = time.time() - start_time
                
                # Update statistics
                self.stats["refactorings_performed"] += 1
                self.stats["total_issues_found"] += len(issues)
                
                return result
            
            # =================================================================
            # STEP 4: REFINEMENT AGENT (Iterative)
            # =================================================================
            self._log("🔧 Refinement Agent: Starting iterative improvement...", "REFINEMENT")
            
            iteration = 1
            while iteration <= max_iterations:
                self._log(f"   Iteration {iteration}/{max_iterations}", "REFINEMENT")
                
                refine_result = self.refiner.refine(
                    original_code=code,
                    current_code=current_code,
                    test_results=test_results,
                    iteration=iteration
                )
                
                if refine_result.get("status") == "refined":
                    current_code = refine_result.get("code", current_code)
                    refinement_count += 1
                    
                    # Test again
                    test_results = self.tester.test_code(code, current_code)
                    
                    if test_results.get("status") == "passed":
                        self._log(f"✅ All tests passed after iteration {iteration}!", "SUCCESS")
                        result["success"] = True
                        result["code"] = current_code
                        result["iterations"] = iteration + 1
                        result["processing_time"] = time.time() - start_time
                        
                        # Update statistics
                        self.stats["refactorings_performed"] += 1
                        self.stats["total_issues_found"] += len(issues)
                        self.stats["avg_refinement_iterations"] = (
                            (self.stats["avg_refinement_iterations"] + refinement_count) / 2
                        )
                        
                        return result
                
                elif refine_result.get("status") in ["no_change", "timeout", "error"]:
                    self._log(f"   Stopping refinement: {refine_result.get('message', 'No progress')}", "REFINEMENT")
                    break
                
                iteration += 1
            
            # If we reach here, refinement didn't fully succeed
            self._log("⚠️ Refactoring completed with warnings - some tests may still fail", "WARNING")
            result["success"] = False
            result["code"] = current_code
            result["iterations"] = refinement_count + 1
            result["processing_time"] = time.time() - start_time
            result["message"] = "Refactoring completed but tests failed"
            
            return result
            
        except Exception as e:
            self._log(f"❌ Error in refactoring pipeline: {str(e)}", "ERROR")
            import traceback
            if self.verbose:
                traceback.print_exc()
            
            result["error"] = str(e)
            result["success"] = False
            result["code"] = original_code
            result["processing_time"] = time.time() - start_time
            
            return result
    
    def refactor_file(self, input_file: str, output_file: str = None, language: str = "python") -> Dict[str, Any]:
        """
        Refactor code from a file
        
        Args:
            input_file: Path to input file
            output_file: Path to output file (optional)
            language: Programming language
            
        Returns:
            Refactoring result dictionary
        """
        try:
            with open(input_file, 'r', encoding='utf-8') as f:
                code = f.read()
            
            self._log(f"📄 Loaded code from {input_file}")
            
            result = self.refactor(code, language)
            
            if output_file:
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(result["code"])
                self._log(f"💾 Saved refactored code to {output_file}")
            
            return result
            
        except FileNotFoundError:
            self._log(f"❌ File not found: {input_file}", "ERROR")
            return {"success": False, "error": f"File not found: {input_file}"}
        except Exception as e:
            self._log(f"❌ Error reading file: {str(e)}", "ERROR")
            return {"success": False, "error": str(e)}
    
    def analyze_code(self, code: str) -> Dict[str, Any]:
        """
        Analyze code without refactoring
        
        Args:
            code: Source code to analyze
            
        Returns:
            Analysis results
        """
        analysis = self.analyzer.analyze(code)
        
        return {
            "issues": analysis.get("issues", []),
            "metrics": analysis.get("metrics", {}),
            "issue_count": len(analysis.get("issues", [])),
            "complexity_score": self._calculate_complexity_score(analysis)
        }
    
    def _calculate_complexity_score(self, analysis: Dict) -> int:
        """Calculate a complexity score from analysis"""
        issues = analysis.get("issues", [])
        metrics = analysis.get("metrics", {})
        
        score = 0
        score += len(issues) * 5
        score += metrics.get("num_functions", 0) * 2
        score += metrics.get("num_classes", 0) * 3
        
        return min(100, score)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get refactoring statistics"""
        return {
            **self.stats,
            "model": self.model,
            "agents": ["Planning", "Execution", "Testing", "Refinement"],
            "prompts_loaded": PROMPTS_AVAILABLE
        }
    
    def reset_statistics(self):
        """Reset statistics"""
        self.stats = {
            "refactorings_performed": 0,
            "total_issues_found": 0,
            "avg_refinement_iterations": 0,
            "total_processing_time": 0
        }
        self._log("📊 Statistics reset")


def main():
    """Command-line interface for RefAgent"""
    
    parser = argparse.ArgumentParser(
        description="RefAgent - Multi-Agent Code Refactoring System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py example.py                    # Refactor example.py
  python main.py example.py -o refactored.py   # Save to specific output file
  python main.py example.java --language java  # Refactor Java file
  python main.py example.py --verbose          # Show detailed logs
  python main.py example.py --analyze-only     # Only analyze, don't refactor
  python main.py example.py --iterations 5     # Set max refinement iterations
        """
    )
    
    parser.add_argument(
        "file",
        help="Source code file to process"
    )
    
    parser.add_argument(
        "-o", "--output",
        help="Output file for refactored code (default: refactored.<ext>)",
        default=None
    )
    
    parser.add_argument(
        "-l", "--language",
        choices=["python", "java"],
        default="python",
        help="Programming language (default: python)"
    )
    
    parser.add_argument(
        "-m", "--model",
        default="codellama:7b",
        help="Ollama model to use (default: codellama:7b)"
    )
    
    parser.add_argument(
        "-i", "--iterations",
        type=int,
        default=3,
        help="Maximum refinement iterations (default: 3)"
    )
    
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose output"
    )
    
    parser.add_argument(
        "--analyze-only",
        action="store_true",
        help="Only analyze code, don't refactor"
    )
    
    parser.add_argument(
        "--stats",
        action="store_true",
        help="Show statistics and exit"
    )
    
    parser.add_argument(
        "--reset-stats",
        action="store_true",
        help="Reset statistics"
    )
    
    args = parser.parse_args()
    
    # Initialize RefAgent
    agent = RefAgent(model=args.model, verbose=args.verbose)
    
    # Handle statistics commands
    if args.reset_stats:
        agent.reset_statistics()
        print("✅ Statistics reset")
        return
    
    if args.stats:
        stats = agent.get_statistics()
        print("\n📊 RefAgent Statistics:")
        print("=" * 40)
        for key, value in stats.items():
            print(f"  {key.replace('_', ' ').title()}: {value}")
        return
    
    # Determine output file if not specified
    if not args.output:
        base, ext = os.path.splitext(args.file)
        args.output = f"{base}_refactored{ext}"
    
    # Analyze only mode
    if args.analyze_only:
        try:
            with open(args.file, 'r', encoding='utf-8') as f:
                code = f.read()
            
            analysis = agent.analyze_code(code)
            
            print("\n📊 Code Analysis Results:")
            print("=" * 60)
            print(f"📁 File: {args.file}")
            print(f"📝 Language: {args.language}")
            print(f"🔍 Issues Found: {analysis['issue_count']}")
            print(f"📊 Complexity Score: {analysis['complexity_score']}/100")
            
            if analysis['issues']:
                print("\n❌ Issues Detected:")
                for i, issue in enumerate(analysis['issues'], 1):
                    print(f"  {i}. {issue.get('description', 'Unknown')}")
                    if 'line' in issue:
                        print(f"     Line: {issue['line']}")
            else:
                print("\n✅ No issues detected!")
            
            if analysis['metrics']:
                print("\n📈 Code Metrics:")
                for key, value in analysis['metrics'].items():
                    print(f"  {key.replace('_', ' ').title()}: {value}")
            
        except Exception as e:
            print(f"❌ Error: {e}")
            return 1
    
    # Refactor mode
    else:
        print("\n" + "="*70)
        print("🚀 REFAGENT - MULTI-AGENT CODE REFACTORING")
        print("="*70)
        print(f"📁 Input:  {args.file}")
        print(f"📁 Output: {args.output}")
        print(f"📝 Language: {args.language}")
        print(f"🤖 Model: {args.model}")
        print(f"🔄 Max Iterations: {args.iterations}")
        print("="*70 + "\n")
        
        result = agent.refactor_file(
            input_file=args.file,
            output_file=args.output,
            language=args.language
        )
        
        print("\n" + "="*70)
        print("📊 REFACTORING RESULTS")
        print("="*70)
        
        if result.get("success"):
            print("✅ STATUS: SUCCESS")
        else:
            print("⚠️ STATUS: COMPLETED WITH WARNINGS")
        
        print(f"⏱️  Time: {result.get('processing_time', 0):.2f}s")
        print(f"🔄 Iterations: {result.get('iterations', 0)}")
        
        if result.get("issues"):
            print(f"\n📋 Issues Found ({len(result['issues'])}):")
            for i, issue in enumerate(result['issues'][:5], 1):
                print(f"  {i}. {issue}")
            if len(result['issues']) > 5:
                print(f"     ... and {len(result['issues']) - 5} more")
        
        if result.get("techniques"):
            print(f"\n🔧 Techniques Applied:")
            print(f"  {', '.join(result['techniques'])}")
        
        if result.get("test_results"):
            tests = result["test_results"]
            print(f"\n🧪 Test Results:")
            print(f"  ✅ Passed: {tests.get('tests_passed', 0)}")
            print(f"  ❌ Failed: {tests.get('tests_failed', 0)}")
        
        if result.get("error"):
            print(f"\n❌ Error: {result['error']}")
        
        print("\n" + "="*70)
        print(f"💾 Refactored code saved to: {args.output}")
        print("="*70 + "\n")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())