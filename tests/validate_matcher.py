"""
Validation script for Resume Matcher accuracy testing
Run this to validate your matcher scores against ground truth
"""

import json
import sys
from pathlib import Path
from typing import List, Dict, Tuple
import pandas as pd

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from core.matcher import ProfessionalMatcher
from core.parser import ResumeParser

class MatcherValidator:
    """Validates matcher accuracy against labeled test cases"""
    
    def __init__(self):
        self.matcher = ProfessionalMatcher()
        self.parser = ResumeParser()
        
    def create_test_dataset(self) -> List[Dict]:
        """Load test cases from CSV"""
        import pandas as pd
        
        # Load from CSV instead of hardcoding
        df = pd.read_csv('test_data/validation_cases.csv')
        
        test_cases = []
        for _, row in df.iterrows():
            test_cases.append({
                'id': row['id'],
                'resume_path': row['resume_path'],
                'job_description': row['job_description'],
                'expected_score': row['expected_score'],
                'reasoning': row['reasoning']
            })
        
        return test_cases
    
    def run_validation(self, test_cases: List[Dict]) -> pd.DataFrame:
        """
        Run matcher on test cases and compare with ground truth
        """
        results = []
        
        for case in test_cases:
            # Parse resume
            resume_data = self.parser.parse_resume(case['resume_path'])
            
            # Run matcher
            match_result = self.matcher.match(
                resume_data=resume_data,
                job_description=case['job_description']
            )
            
            actual_score = match_result['overall_score']
            expected_score = case['expected_score']
            error = abs(actual_score - expected_score)
            
            results.append({
                'id': case['id'],
                'expected': expected_score,
                'actual': actual_score,
                'error': error,
                'within_10': error <= 10,  # Acceptable threshold
                'within_5': error <= 5,    # Good threshold
                'reasoning': case['reasoning']
            })
        
        df = pd.DataFrame(results)
        return df
    
    def calculate_metrics(self, results_df: pd.DataFrame) -> Dict:
        """
        Calculate validation metrics
        """
        metrics = {
            'mean_absolute_error': results_df['error'].mean(),
            'median_error': results_df['error'].median(),
            'max_error': results_df['error'].max(),
            'accuracy_within_10': (results_df['within_10'].sum() / len(results_df)) * 100,
            'accuracy_within_5': (results_df['within_5'].sum() / len(results_df)) * 100,
            'correlation': results_df[['expected', 'actual']].corr().iloc[0, 1]
        }
        return metrics
    
    def identify_calibration_issues(self, results_df: pd.DataFrame) -> List[str]:
        """
        Identify systematic biases in scoring
        """
        issues = []
        
        # Check for consistent over/under-scoring
        avg_diff = (results_df['actual'] - results_df['expected']).mean()
        if avg_diff > 5:
            issues.append(f"⚠️ OVER-SCORING: Average {avg_diff:.1f}% too high")
        elif avg_diff < -5:
            issues.append(f"⚠️ UNDER-SCORING: Average {abs(avg_diff):.1f}% too low")
        
        # Check for score compression (all scores too similar)
        score_std = results_df['actual'].std()
        if score_std < 10:
            issues.append(f"⚠️ SCORE COMPRESSION: std={score_std:.1f} (should be >10)")
        
        # Check for poor correlation
        corr = results_df[['expected', 'actual']].corr().iloc[0, 1]
        if corr < 0.7:
            issues.append(f"⚠️ LOW CORRELATION: {corr:.2f} (should be >0.7)")
        
        return issues
    
    def generate_report(self, results_df: pd.DataFrame, metrics: Dict, 
                       issues: List[str]) -> str:
        """
        Generate validation report
        """
        report = f"""
═══════════════════════════════════════════════════
  MATCHER VALIDATION REPORT
═══════════════════════════════════════════════════

📊 ACCURACY METRICS
--------------------------------------------------
Mean Absolute Error:     {metrics['mean_absolute_error']:.1f}%
Median Error:            {metrics['median_error']:.1f}%
Max Error:               {metrics['max_error']:.1f}%
Accuracy (±10%):         {metrics['accuracy_within_10']:.1f}%
Accuracy (±5%):          {metrics['accuracy_within_5']:.1f}%
Correlation:             {metrics['correlation']:.3f}

🎯 PASS/FAIL CRITERIA
--------------------------------------------------
✓ Mean Error < 8%:       {'✅ PASS' if metrics['mean_absolute_error'] < 8 else '❌ FAIL'}
✓ 80% within ±10%:       {'✅ PASS' if metrics['accuracy_within_10'] >= 80 else '❌ FAIL'}
✓ Correlation > 0.7:     {'✅ PASS' if metrics['correlation'] > 0.7 else '❌ FAIL'}

⚠️  IDENTIFIED ISSUES
--------------------------------------------------
"""
        if issues:
            for issue in issues:
                report += f"{issue}\n"
        else:
            report += "✅ No systematic issues detected\n"
        
        report += f"""
📋 WORST PREDICTIONS (Top 5)
--------------------------------------------------
"""
        worst_cases = results_df.nlargest(5, 'error')
        for _, case in worst_cases.iterrows():
            report += f"ID: {case['id']} | Expected: {case['expected']}% | "
            report += f"Actual: {case['actual']}% | Error: {case['error']}%\n"
            report += f"   Reason: {case['reasoning']}\n\n"
        
        return report


def main():
    """Run validation pipeline"""
    print("🚀 Starting Matcher Validation...\n")
    
    validator = MatcherValidator()
    
    # Step 1: Create/load test dataset
    print("📝 Loading test dataset...")
    test_cases = validator.create_test_dataset()
    print(f"   Loaded {len(test_cases)} test cases\n")
    
    # Step 2: Run validation
    print("⚙️  Running matcher on all test cases...")
    results_df = validator.run_validation(test_cases)
    print("   ✅ Complete\n")
    
    # Step 3: Calculate metrics
    print("📊 Calculating metrics...")
    metrics = validator.calculate_metrics(results_df)
    
    # Step 4: Identify issues
    issues = validator.identify_calibration_issues(results_df)
    
    # Step 5: Generate report
    report = validator.generate_report(results_df, metrics, issues)
    print(report)
    
    # Step 6: Save results
    results_df.to_csv('data/validation_results.csv', index=False)
    with open('data/validation_report.txt', 'w') as f:
        f.write(report)
    
    print("\n💾 Results saved to:")
    print("   - data/validation_results.csv")
    print("   - data/validation_report.txt")


if __name__ == "__main__":
    main()