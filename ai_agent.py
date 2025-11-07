"""
AI Agent Module
Provides intelligent analysis and recommendations using LLM capabilities
"""

import json
import os
from typing import Dict, List, Any, Optional
from datetime import datetime

try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

try:
    from anthropic import Anthropic
    ANTHROPIC_AVAILABLE = True
except ImportError:
    ANTHROPIC_AVAILABLE = False

# Import API key helper
try:
    from api_config import get_api_key
except ImportError:
    def get_api_key(provider='openai'):
        if provider == 'openai':
            return os.getenv('OPENAI_API_KEY')
        elif provider == 'anthropic':
            return os.getenv('ANTHROPIC_API_KEY')
        return None


class AIAgent:
    """AI-powered agent for intelligent security analysis and recommendations"""
    
    def __init__(self, provider: str = 'openai', model: Optional[str] = None, api_key: Optional[str] = None):
        """
        Initialize AI Agent
        
        Args:
            provider: LLM provider ('openai', 'anthropic', or 'local')
            model: Model name (defaults based on provider)
            api_key: API key for the provider (if not provided, will try to load from env/config)
        """
        self.provider = provider.lower()
        self.model = model
        
        # Get API key: explicit > environment variable > config file
        if api_key:
            self.api_key = api_key
        else:
            self.api_key = get_api_key(self.provider)
        
        if self.provider == 'openai':
            if not OPENAI_AVAILABLE:
                raise ImportError("openai package required. Install with: pip install openai")
            if not self.api_key:
                raise ValueError("OpenAI API key required. Set OPENAI_API_KEY environment variable.")
            self.client = openai.OpenAI(api_key=self.api_key)
            self.model = model or 'gpt-4o-mini'
        
        elif self.provider == 'anthropic':
            if not ANTHROPIC_AVAILABLE:
                raise ImportError("anthropic package required. Install with: pip install anthropic")
            if not self.api_key:
                raise ValueError("Anthropic API key required. Set ANTHROPIC_API_KEY environment variable.")
            self.client = Anthropic(api_key=self.api_key)
            self.model = model or 'claude-3-haiku-20240307'
        
        else:
            # Fallback to rule-based if no LLM available
            self.client = None
            self.model = None
    
    def analyze_configuration(self, config_data: Dict[str, Any], config_file_name: str) -> Dict[str, Any]:
        """
        Use AI to analyze configuration and identify security concerns
        
        Args:
            config_data: Configuration data dictionary
            config_file_name: Name of configuration file
            
        Returns:
            AI analysis results
        """
        if not self.client:
            return self._fallback_analysis(config_data)
        
        # Prepare prompt for AI analysis
        prompt = self._create_analysis_prompt(config_data, config_file_name)
        
        try:
            if self.provider == 'openai':
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": self._get_system_prompt()},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.3,
                    max_tokens=2000
                )
                analysis_text = response.choices[0].message.content
            
            elif self.provider == 'anthropic':
                response = self.client.messages.create(
                    model=self.model,
                    max_tokens=2000,
                    system=self._get_system_prompt(),
                    messages=[
                        {"role": "user", "content": prompt}
                    ]
                )
                analysis_text = response.content[0].text
            
            # Parse AI response
            return self._parse_ai_response(analysis_text, config_data)
        
        except Exception as e:
            print(f"Warning: AI analysis failed: {str(e)}. Falling back to rule-based analysis.")
            return self._fallback_analysis(config_data)
    
    def enhance_recommendations(self, findings: List[Dict[str, Any]], config_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Use AI to enhance remediation recommendations with context-aware suggestions
        
        Args:
            findings: List of security findings
            config_data: Original configuration data
            
        Returns:
            Enhanced findings with improved recommendations
        """
        if not self.client or not findings:
            return findings
        
        enhanced_findings = []
        
        for finding in findings:
            if self.client:
                try:
                    enhanced_recommendation = self._generate_contextual_recommendation(
                        finding, config_data
                    )
                    finding['ai_enhanced_remediation'] = enhanced_recommendation
                    finding['remediation'] = enhanced_recommendation  # Replace with AI version
                except Exception as e:
                    # Keep original recommendation if AI fails
                    print(f"Warning: Could not enhance recommendation for {finding['rule_id']}: {str(e)}")
            
            enhanced_findings.append(finding)
        
        return enhanced_findings
    
    def generate_executive_summary(self, audit_results: Dict[str, Any]) -> str:
        """
        Generate intelligent executive summary using AI
        
        Args:
            audit_results: Complete audit results
            
        Returns:
            AI-generated executive summary
        """
        if not self.client:
            return self._fallback_summary(audit_results)
        
        prompt = f"""
        Generate a concise executive summary (2-3 paragraphs) for a cloud security audit report.
        
        Key Information:
        - Configuration File: {audit_results['config_file']}
        - Compliance Score: {audit_results['compliance_score']:.1f}%
        - Total Findings: {len(audit_results['findings'])}
        - Critical: {audit_results['summary']['CRITICAL']}
        - High: {audit_results['summary']['HIGH']}
        - Medium: {audit_results['summary']['MEDIUM']}
        - Low: {audit_results['summary']['LOW']}
        
        Provide a professional summary that:
        1. Highlights the overall security posture
        2. Identifies the most critical risks
        3. Provides strategic recommendations for improvement
        
        Be concise, professional, and actionable.
        """
        
        try:
            if self.provider == 'openai':
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": "You are a cloud security expert writing executive summaries."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.5,
                    max_tokens=500
                )
                return response.choices[0].message.content
            
            elif self.provider == 'anthropic':
                response = self.client.messages.create(
                    model=self.model,
                    max_tokens=500,
                    system="You are a cloud security expert writing executive summaries.",
                    messages=[{"role": "user", "content": prompt}]
                )
                return response.content[0].text
        
        except Exception as e:
            print(f"Warning: AI summary generation failed: {str(e)}")
            return self._fallback_summary(audit_results)
    
    def _get_system_prompt(self) -> str:
        """Get system prompt for AI agent"""
        return """You are an expert cloud security analyst specializing in AWS, Azure, and GCP security configurations.
        Your role is to:
        1. Analyze cloud configuration files for security vulnerabilities
        2. Identify compliance issues against industry standards (CIS, NIST, PCI-DSS)
        3. Provide specific, actionable remediation recommendations
        4. Prioritize findings based on risk and business impact
        
        Always be specific, technical, and provide actionable guidance."""
    
    def _create_analysis_prompt(self, config_data: Dict[str, Any], config_file_name: str) -> str:
        """Create prompt for configuration analysis"""
        config_summary = json.dumps(config_data, indent=2)
        
        return f"""Analyze the following cloud configuration file for security vulnerabilities and compliance issues.

Configuration File: {config_file_name}

Configuration Data:
{config_summary}

Please identify:
1. Security vulnerabilities and misconfigurations
2. Compliance issues (CIS, NIST, PCI-DSS)
3. Best practice violations
4. Risk assessment for each finding

Provide your analysis in JSON format with the following structure:
{{
    "findings": [
        {{
            "rule_id": "AI-FINDING-1",
            "severity": "CRITICAL|HIGH|MEDIUM|LOW",
            "category": "IAM|S3|EC2|RDS|etc",
            "description": "Detailed description",
            "risk": "Risk assessment",
            "remediation": "Specific remediation steps"
        }}
    ],
    "overall_assessment": "Overall security posture assessment",
    "priority_recommendations": ["Top 3 priority actions"]
}}"""
    
    def _parse_ai_response(self, ai_text: str, config_data: Dict[str, Any]) -> Dict[str, Any]:
        """Parse AI response and extract findings"""
        try:
            # Try to extract JSON from response
            json_start = ai_text.find('{')
            json_end = ai_text.rfind('}') + 1
            if json_start >= 0 and json_end > json_start:
                json_str = ai_text[json_start:json_end]
                parsed = json.loads(json_str)
                return parsed
        except:
            pass
        
        # Fallback: return structured response
        return {
            "findings": [],
            "overall_assessment": ai_text,
            "priority_recommendations": []
        }
    
    def _generate_contextual_recommendation(self, finding: Dict[str, Any], config_data: Dict[str, Any]) -> str:
        """Generate contextual remediation recommendation"""
        prompt = f"""Given this security finding, provide a detailed, step-by-step remediation guide.

Finding:
- Rule ID: {finding['rule_id']}
- Rule Name: {finding['rule_name']}
- Severity: {finding['severity']}
- Category: {finding['category']}
- Description: {finding['description']}
- Resource: {finding['resource']}
- Current Remediation: {finding.get('remediation', 'N/A')}

Provide a comprehensive remediation guide that includes:
1. Specific AWS CLI commands or console steps
2. Configuration changes needed
3. Verification steps
4. Best practices to prevent recurrence

Be specific and actionable."""
        
        try:
            if self.provider == 'openai':
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": "You are a cloud security expert providing remediation guidance."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.3,
                    max_tokens=500
                )
                return response.choices[0].message.content
            
            elif self.provider == 'anthropic':
                response = self.client.messages.create(
                    model=self.model,
                    max_tokens=500,
                    system="You are a cloud security expert providing remediation guidance.",
                    messages=[{"role": "user", "content": prompt}]
                )
                return response.content[0].text
        except:
            return finding.get('remediation', 'Review configuration and apply security best practices.')
    
    def _fallback_analysis(self, config_data: Dict[str, Any]) -> Dict[str, Any]:
        """Fallback analysis when AI is not available"""
        return {
            "findings": [],
            "overall_assessment": "AI analysis not available. Using rule-based checks.",
            "priority_recommendations": []
        }
    
    def _fallback_summary(self, audit_results: Dict[str, Any]) -> str:
        """Fallback summary when AI is not available"""
        score = audit_results['compliance_score']
        critical = audit_results['summary']['CRITICAL']
        high = audit_results['summary']['HIGH']
        
        if score >= 90:
            status = "excellent"
        elif score >= 70:
            status = "good"
        elif score >= 50:
            status = "fair"
        else:
            status = "poor"
        
        summary = f"""This audit of {audit_results['config_file']} reveals a {status} security posture with a compliance score of {score:.1f}%.
        
        The configuration has {critical} critical findings and {high} high-severity issues that require immediate attention.
        
        It is recommended to prioritize remediation of critical findings first, followed by high-severity issues, to improve the overall security posture."""
        
        return summary

