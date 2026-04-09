"""
CrewAI Pattern - Multi-Agent Healthcare Analysis
"""

import json
from datetime import datetime

class QualityAgent:
    """Agent 1: Checks data quality"""
    def analyze(self, data):
        print("\n[Quality Agent] Analyzing data quality...")
        issues = []
        
        for record in data:
            if not record.get("employee_id"):
                issues.append("Missing employee ID")
            if not record.get("full_name"):
                issues.append("Missing name")
        
        score = max(0, 100 - (len(issues) * 10))
        
        result = {
            "quality_score": score,
            "total_records": len(data),
            "issues_found": len(issues),
            "status": "PASS" if score >= 70 else "FAIL"
        }
        print(f"   Quality Score: {score}%")
        print(f"   Status: {result['status']}")
        return result

class OperationsAgent:
    """Agent 2: Analyzes staffing patterns"""
    def analyze(self, data):
        print("\n[Operations Agent] Analyzing staffing...")
        
        total = len(data)
        
        result = {
            "total_staff": total,
            "unique_ids": len(set(r.get("employee_id") for r in data if r.get("employee_id"))),
            "recommendations": [
                "Validate all employee IDs match HR records",
                "Standardize name formatting across all entries"
            ]
        }
        print(f"   Total Staff: {total}")
        print(f"   Recommendations: {len(result['recommendations'])}")
        return result

class ComplianceAgent:
    """Agent 3: Checks compliance"""
    def analyze(self, data):
        print("\n[Compliance Agent] Checking compliance...")
        
        risks = []
        for record in data:
            if record.get("employee_id") and len(record["employee_id"]) < 4:
                risks.append("Inconsistent ID format")
                break
        
        result = {
            "risk_level": "HIGH" if risks else "LOW",
            "risks": risks,
            "compliant": len(risks) == 0
        }
        print(f"   Risk Level: {result['risk_level']}")
        print(f"   Compliant: {result['compliant']}")
        return result

class ReportAgent:
    """Agent 4: Generates final report"""
    def generate(self, quality, operations, compliance):
        print("\n[Report Agent] Generating executive summary...")
        
        report = f"""
========================================
HEALTHCARE STAFF INTELLIGENCE REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
========================================

EXECUTIVE SUMMARY
-----------------
Total staff records analyzed: {operations['total_staff']}
Data quality score: {quality['quality_score']}%
Overall compliance risk: {compliance['risk_level']}

KEY FINDINGS
------------
{operations['recommendations'][0]}

STATUS
------
Quality Check: {quality['status']}
Compliance: {'PASS' if compliance['compliant'] else 'FAIL'}

========================================
END OF REPORT
"""
        print("   Report generated successfully")
        return report

def load_extracted_data(filename="reports/employees.json"):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"File not found: {filename}")
        return []

def main():
    print("=" * 60)
    print("CREWAI PATTERN - MULTI-AGENT HEALTHCARE ANALYSIS")
    print("=" * 60)
    
    # Load extracted data
    data = load_extracted_data()
    
    if not data:
        print("No data found. Run healthcare_scraper.py first.")
        return
    
    print(f"\nLoaded {len(data)} employee records")
    
    # Run agents
    quality_agent = QualityAgent()
    ops_agent = OperationsAgent()
    compliance_agent = ComplianceAgent()
    report_agent = ReportAgent()
    
    quality_result = quality_agent.analyze(data)
    ops_result = ops_agent.analyze(data)
    compliance_result = compliance_agent.analyze(data)
    report = report_agent.generate(quality_result, ops_result, compliance_result)
    
    # Save report
    with open("reports/crewai_report.txt", "w") as f:
        f.write(report)
    print("\n📁 Report saved: reports/crewai_report.txt")
    
    print("\n" + report)

if __name__ == "__main__":
    main()
