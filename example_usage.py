#!/usr/bin/env python3
"""
Example usage script for Cloud Security Configuration Audit Agent
Demonstrates how to use the application programmatically
"""

from pathlib import Path
from config_parser import ConfigParser
from audit_engine import SecurityAuditEngine
from report_generator import ReportGenerator


def example_audit():
    """Example of using the audit system programmatically"""
    
    # Example 1: Audit a vulnerable configuration
    print("="*60)
    print("Example 1: Auditing vulnerable configuration")
    print("="*60)
    
    config_path = Path("sample_configs/aws_config_vulnerable.json")
    config_parser = ConfigParser()
    config_data = config_parser.parse(config_path)
    
    audit_engine = SecurityAuditEngine(standard='aws_cis')
    audit_results = audit_engine.audit(config_data, config_path.name)
    
    print(f"Compliance Score: {audit_results['compliance_score']:.1f}%")
    print(f"Total Findings: {len(audit_results['findings'])}")
    print(f"Critical: {audit_results['summary']['CRITICAL']}")
    print(f"High: {audit_results['summary']['HIGH']}")
    
    # Generate reports
    report_generator = ReportGenerator()
    report_generator.generate_text_report(audit_results, "example_vulnerable_report.txt")
    print("\nText report generated: example_vulnerable_report.txt")
    
    # Example 2: Audit a secure configuration
    print("\n" + "="*60)
    print("Example 2: Auditing secure configuration")
    print("="*60)
    
    config_path = Path("sample_configs/aws_config_good.json")
    config_data = config_parser.parse(config_path)
    
    audit_results = audit_engine.audit(config_data, config_path.name)
    
    print(f"Compliance Score: {audit_results['compliance_score']:.1f}%")
    print(f"Total Findings: {len(audit_results['findings'])}")
    
    report_generator.generate_text_report(audit_results, "example_good_report.txt")
    print("\nText report generated: example_good_report.txt")
    
    # Example 3: Audit against all standards
    print("\n" + "="*60)
    print("Example 3: Auditing against all standards")
    print("="*60)
    
    audit_engine_all = SecurityAuditEngine(standard='all')
    audit_results = audit_engine_all.audit(config_data, config_path.name)
    
    print(f"Compliance Score: {audit_results['compliance_score']:.1f}%")
    print(f"Total Checks: {audit_results['total_checks']}")
    print(f"Total Findings: {len(audit_results['findings'])}")
    
    # Generate PDF report
    try:
        report_generator.generate_pdf_report(audit_results, "example_all_standards_report.pdf")
        print("\nPDF report generated: example_all_standards_report.pdf")
    except ImportError:
        print("\nPDF generation requires reportlab. Install with: pip install reportlab")


if __name__ == '__main__':
    example_audit()

