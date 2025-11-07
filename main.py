#!/usr/bin/env python3
"""
AI Agent for Cloud Security Configuration Audit and Recommendations
Main entry point for the application
"""

import argparse
import sys
import os
from pathlib import Path
from audit_engine import SecurityAuditEngine
from report_generator import ReportGenerator
from config_parser import ConfigParser

# Try to import AI agent (optional)
try:
    from ai_agent import AIAgent
    AI_AVAILABLE = True
except ImportError:
    AI_AVAILABLE = False


def main():
    """Main function to run the security audit"""
    parser = argparse.ArgumentParser(
        description='Cloud Security Configuration Audit and Recommendations'
    )
    parser.add_argument(
        'config_file',
        type=str,
        help='Path to cloud configuration file (JSON or YAML)'
    )
    parser.add_argument(
        '--output',
        '-o',
        type=str,
        default='audit_report',
        help='Output file name (without extension)'
    )
    parser.add_argument(
        '--format',
        '-f',
        type=str,
        choices=['text', 'pdf', 'both'],
        default='both',
        help='Output format: text, pdf, or both (default: both)'
    )
    parser.add_argument(
        '--standard',
        '-s',
        type=str,
        default='aws_cis',
        choices=['aws_cis', 'nist', 'pci_dss', 'all'],
        help='Security standard to check against (default: aws_cis)'
    )
    parser.add_argument(
        '--ai',
        action='store_true',
        help='Enable AI-powered analysis and recommendations (requires API key)'
    )
    parser.add_argument(
        '--ai-provider',
        type=str,
        choices=['openai', 'anthropic'],
        default='openai',
        help='AI provider to use (default: openai)'
    )
    parser.add_argument(
        '--ai-model',
        type=str,
        help='AI model to use (defaults based on provider)'
    )
    
    args = parser.parse_args()
    
    # Validate input file
    config_path = Path(args.config_file)
    if not config_path.exists():
        print(f"Error: Configuration file '{args.config_file}' not found.")
        sys.exit(1)
    
    try:
        # Parse configuration file
        print(f"Parsing configuration file: {config_path}")
        config_parser = ConfigParser()
        config_data = config_parser.parse(config_path)
        
        # Initialize AI Agent if requested
        ai_agent = None
        if args.ai:
            if not AI_AVAILABLE:
                print("Warning: AI agent not available. Install with: pip install openai anthropic")
                print("Continuing with rule-based audit only...")
            else:
                try:
                    print(f"Initializing AI agent ({args.ai_provider})...")
                    ai_agent = AIAgent(
                        provider=args.ai_provider,
                        model=args.ai_model
                    )
                    print("AI agent initialized successfully!")
                except Exception as e:
                    print(f"Warning: Could not initialize AI agent: {str(e)}")
                    print("Continuing with rule-based audit only...")
                    ai_agent = None
        
        # Perform security audit
        print(f"Running security audit against {args.standard} standard...")
        audit_engine = SecurityAuditEngine(standard=args.standard)
        audit_results = audit_engine.audit(config_data, config_path.name)
        
        # AI-powered enhancements
        if ai_agent:
            print("Enhancing findings with AI analysis...")
            try:
                # Enhance recommendations with AI
                audit_results['findings'] = ai_agent.enhance_recommendations(
                    audit_results['findings'],
                    config_data
                )
                
                # Generate AI executive summary
                ai_summary = ai_agent.generate_executive_summary(audit_results)
                audit_results['ai_executive_summary'] = ai_summary
                
                # Perform additional AI analysis
                ai_analysis = ai_agent.analyze_configuration(config_data, config_path.name)
                audit_results['ai_analysis'] = ai_analysis
                
                print("AI enhancements completed!")
            except Exception as e:
                print(f"Warning: AI enhancement failed: {str(e)}")
                print("Using rule-based findings only...")
        
        # Generate reports
        print(f"Generating audit report...")
        report_generator = ReportGenerator()
        
        if args.format in ['text', 'both']:
            text_report_path = f"{args.output}.txt"
            report_generator.generate_text_report(audit_results, text_report_path)
            print(f"Text report generated: {text_report_path}")
        
        if args.format in ['pdf', 'both']:
            pdf_report_path = f"{args.output}.pdf"
            report_generator.generate_pdf_report(audit_results, pdf_report_path)
            print(f"PDF report generated: {pdf_report_path}")
        
        # Print summary
        print("\n" + "="*60)
        print("AUDIT SUMMARY")
        print("="*60)
        print(f"Total Findings: {len(audit_results['findings'])}")
        critical = sum(1 for f in audit_results['findings'] if f['severity'] == 'CRITICAL')
        high = sum(1 for f in audit_results['findings'] if f['severity'] == 'HIGH')
        medium = sum(1 for f in audit_results['findings'] if f['severity'] == 'MEDIUM')
        low = sum(1 for f in audit_results['findings'] if f['severity'] == 'LOW')
        print(f"  - CRITICAL: {critical}")
        print(f"  - HIGH: {high}")
        print(f"  - MEDIUM: {medium}")
        print(f"  - LOW: {low}")
        print(f"Compliance Score: {audit_results['compliance_score']:.1f}%")
        print("="*60)
        
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()

