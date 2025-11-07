"""
Report Generator
Generates text and PDF audit reports
"""

from typing import Dict, List, Any
from datetime import datetime
import os

try:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False


class ReportGenerator:
    """Generate security audit reports in text and PDF formats"""
    
    def __init__(self):
        self.severity_colors = {
            'CRITICAL': '\033[91m',  # Red
            'HIGH': '\033[93m',      # Yellow
            'MEDIUM': '\033[94m',    # Blue
            'LOW': '\033[92m',       # Green
            'RESET': '\033[0m'       # Reset
        }
    
    def generate_text_report(self, audit_results: Dict[str, Any], output_path: str):
        """Generate text format audit report"""
        with open(output_path, 'w', encoding='utf-8') as f:
            # Header
            f.write("="*80 + "\n")
            f.write("CLOUD SECURITY CONFIGURATION AUDIT REPORT\n")
            f.write("="*80 + "\n\n")
            
            # Metadata
            f.write(f"Configuration File: {audit_results['config_file']}\n")
            f.write(f"Audit Date: {audit_results['audit_date']}\n")
            f.write(f"Security Standard: {audit_results['standard']}\n")
            f.write(f"Total Checks Performed: {audit_results['total_checks']}\n")
            f.write(f"Compliance Score: {audit_results['compliance_score']:.1f}%\n")
            f.write("\n" + "="*80 + "\n\n")
            
            # Summary
            f.write("EXECUTIVE SUMMARY\n")
            f.write("-"*80 + "\n")
            
            # AI-generated executive summary if available
            if 'ai_executive_summary' in audit_results:
                f.write("\nAI-Generated Analysis:\n")
                f.write("-"*80 + "\n")
                f.write(audit_results['ai_executive_summary'])
                f.write("\n\n")
            
            summary = audit_results['summary']
            f.write(f"Critical Findings: {summary['CRITICAL']}\n")
            f.write(f"High Findings: {summary['HIGH']}\n")
            f.write(f"Medium Findings: {summary['MEDIUM']}\n")
            f.write(f"Low Findings: {summary['LOW']}\n")
            if summary['ERROR'] > 0:
                f.write(f"Errors: {summary['ERROR']}\n")
            f.write("\n")
            
            # Findings by severity
            findings = audit_results['findings']
            if not findings:
                f.write("✓ No security issues found. Configuration is compliant.\n\n")
            else:
                # Group by severity
                severity_order = ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW', 'ERROR']
                for severity in severity_order:
                    severity_findings = [f for f in findings if f['severity'] == severity]
                    if severity_findings:
                        f.write(f"\n{severity} SEVERITY FINDINGS ({len(severity_findings)})\n")
                        f.write("="*80 + "\n")
                        for idx, finding in enumerate(severity_findings, 1):
                            f.write(f"\n[{idx}] {finding['rule_id']}: {finding['rule_name']}\n")
                            f.write(f"    Standard: {finding['standard']}\n")
                            f.write(f"    Category: {finding['category']}\n")
                            f.write(f"    Resource: {finding['resource']}\n")
                            f.write(f"    Status: {finding['status']}\n")
                            f.write(f"    Description: {finding['description']}\n")
                            remediation = finding.get('ai_enhanced_remediation', finding.get('remediation', ''))
                            if remediation:
                                f.write(f"    Remediation: {remediation}\n")
                            if 'ai_enhanced_remediation' in finding:
                                f.write(f"    [AI-Enhanced Recommendation]\n")
                            f.write("-"*80 + "\n")
            
            # Recommendations
            f.write("\n\nRECOMMENDATIONS\n")
            f.write("="*80 + "\n")
            if findings:
                critical_count = summary['CRITICAL']
                high_count = summary['HIGH']
                
                if critical_count > 0:
                    f.write("1. IMMEDIATE ACTION REQUIRED: Address all CRITICAL findings as they pose\n")
                    f.write("   significant security risks.\n\n")
                
                if high_count > 0:
                    f.write("2. HIGH PRIORITY: Review and remediate HIGH severity findings within\n")
                    f.write("   the next 7 days.\n\n")
                
                f.write("3. Review all findings and implement recommended remediation steps.\n\n")
                f.write("4. Establish a regular audit schedule to ensure ongoing compliance.\n\n")
                f.write("5. Consider implementing automated compliance checks in your CI/CD pipeline.\n\n")
            else:
                f.write("✓ Configuration is compliant. Continue monitoring and regular audits.\n\n")
            
            # Footer
            f.write("\n" + "="*80 + "\n")
            f.write("Report generated by Cloud Security Configuration Audit Agent\n")
            f.write("="*80 + "\n")
    
    def generate_pdf_report(self, audit_results: Dict[str, Any], output_path: str):
        """Generate PDF format audit report"""
        if not REPORTLAB_AVAILABLE:
            raise ImportError(
                "reportlab is required for PDF generation. "
                "Install it with: pip install reportlab"
            )
        
        doc = SimpleDocTemplate(output_path, pagesize=letter)
        story = []
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=18,
            textColor=colors.HexColor('#1a1a1a'),
            spaceAfter=30,
            alignment=1  # Center
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#2c3e50'),
            spaceAfter=12,
            spaceBefore=12
        )
        
        # Title
        story.append(Paragraph("Cloud Security Configuration Audit Report", title_style))
        story.append(Spacer(1, 0.2*inch))
        
        # Metadata table
        metadata_data = [
            ['Configuration File:', audit_results['config_file']],
            ['Audit Date:', audit_results['audit_date']],
            ['Security Standard:', audit_results['standard']],
            ['Total Checks:', str(audit_results['total_checks'])],
            ['Compliance Score:', f"{audit_results['compliance_score']:.1f}%"]
        ]
        metadata_table = Table(metadata_data, colWidths=[2*inch, 4*inch])
        metadata_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 8),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        story.append(metadata_table)
        story.append(Spacer(1, 0.3*inch))
        
        # Executive Summary
        story.append(Paragraph("Executive Summary", heading_style))
        summary = audit_results['summary']
        summary_data = [
            ['Severity', 'Count'],
            ['Critical', str(summary['CRITICAL'])],
            ['High', str(summary['HIGH'])],
            ['Medium', str(summary['MEDIUM'])],
            ['Low', str(summary['LOW'])]
        ]
        if summary['ERROR'] > 0:
            summary_data.append(['Errors', str(summary['ERROR'])])
        
        summary_table = Table(summary_data, colWidths=[3*inch, 3*inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#34495e')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 11),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
            ('TOPPADDING', (0, 0), (-1, -1), 10),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#ecf0f1')])
        ]))
        story.append(summary_table)
        story.append(Spacer(1, 0.3*inch))
        
        # Findings
        findings = audit_results['findings']
        if not findings:
            story.append(Paragraph("✓ No security issues found. Configuration is compliant.", styles['Normal']))
        else:
            # Group by severity
            severity_order = ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW', 'ERROR']
            severity_colors_map = {
                'CRITICAL': colors.HexColor('#e74c3c'),
                'HIGH': colors.HexColor('#e67e22'),
                'MEDIUM': colors.HexColor('#f39c12'),
                'LOW': colors.HexColor('#27ae60'),
                'ERROR': colors.HexColor('#95a5a6')
            }
            
            for severity in severity_order:
                severity_findings = [f for f in findings if f['severity'] == severity]
                if severity_findings:
                    story.append(PageBreak())
                    severity_heading = Paragraph(
                        f"{severity} Severity Findings ({len(severity_findings)})",
                        heading_style
                    )
                    story.append(severity_heading)
                    
                    for idx, finding in enumerate(severity_findings, 1):
                        finding_text = f"""
                        <b>[{idx}] {finding['rule_id']}: {finding['rule_name']}</b><br/>
                        <b>Standard:</b> {finding['standard']}<br/>
                        <b>Category:</b> {finding['category']}<br/>
                        <b>Resource:</b> {finding['resource']}<br/>
                        <b>Status:</b> {finding['status']}<br/>
                        <b>Description:</b> {finding['description']}<br/>
                        <b>Remediation:</b> {finding['remediation']}<br/>
                        """
                        story.append(Paragraph(finding_text, styles['Normal']))
                        story.append(Spacer(1, 0.2*inch))
            
            # Recommendations
            story.append(PageBreak())
            story.append(Paragraph("Recommendations", heading_style))
            recommendations = []
            
            if summary['CRITICAL'] > 0:
                recommendations.append(
                    "1. <b>IMMEDIATE ACTION REQUIRED:</b> Address all CRITICAL findings as they pose "
                    "significant security risks."
                )
            
            if summary['HIGH'] > 0:
                recommendations.append(
                    "2. <b>HIGH PRIORITY:</b> Review and remediate HIGH severity findings within the next 7 days."
                )
            
            recommendations.extend([
                "3. Review all findings and implement recommended remediation steps.",
                "4. Establish a regular audit schedule to ensure ongoing compliance.",
                "5. Consider implementing automated compliance checks in your CI/CD pipeline."
            ])
            
            for rec in recommendations:
                story.append(Paragraph(rec, styles['Normal']))
                story.append(Spacer(1, 0.15*inch))
        
        # Build PDF
        doc.build(story)

