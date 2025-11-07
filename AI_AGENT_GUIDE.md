# AI Agent Integration Guide

## Overview

The application now includes **AI Agent capabilities** for intelligent security analysis and context-aware recommendations. The AI agent uses Large Language Models (LLMs) to provide enhanced analysis beyond rule-based checks.

## Features

### 🤖 AI-Powered Analysis
- **Intelligent Configuration Analysis**: Uses LLMs to identify security issues that may not be covered by standard rules
- **Context-Aware Recommendations**: Provides detailed, step-by-step remediation guidance tailored to your specific configuration
- **Executive Summary Generation**: Creates professional executive summaries with strategic insights
- **Risk Assessment**: AI-powered risk analysis and prioritization

### 🔄 Hybrid Approach
- **Rule-Based + AI**: Combines traditional rule-based checks with AI analysis for comprehensive coverage
- **Fallback Support**: Works without AI (rule-based only) if API keys are not configured
- **Multiple Providers**: Supports OpenAI and Anthropic APIs

## Setup

### Option 1: OpenAI (Recommended)

1. **Install OpenAI package**:
```bash
pip install openai
```

2. **Set API key**:
```bash
# Windows PowerShell
$env:OPENAI_API_KEY="your-api-key-here"

# Linux/Mac
export OPENAI_API_KEY="your-api-key-here"
```

Or create a `.env` file:
```
OPENAI_API_KEY=your-api-key-here
```

3. **Get API key**: Sign up at https://platform.openai.com/

### Option 2: Anthropic Claude

1. **Install Anthropic package**:
```bash
pip install anthropic
```

2. **Set API key**:
```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

3. **Get API key**: Sign up at https://console.anthropic.com/

## Usage

### Basic AI-Enabled Audit

```bash
python main.py sample_configs/aws_config_vulnerable.json --ai
```

### Specify AI Provider

```bash
# Use OpenAI (default)
python main.py sample_configs/aws_config_vulnerable.json --ai --ai-provider openai

# Use Anthropic Claude
python main.py sample_configs/aws_config_vulnerable.json --ai --ai-provider anthropic
```

### Specify AI Model

```bash
# Use specific model
python main.py sample_configs/aws_config_vulnerable.json --ai --ai-model gpt-4
python main.py sample_configs/aws_config_vulnerable.json --ai --ai-provider anthropic --ai-model claude-3-opus-20240229
```

### Without AI (Rule-Based Only)

```bash
# Works without API keys
python main.py sample_configs/aws_config_vulnerable.json
```

## What AI Adds

### 1. Enhanced Recommendations
- **Before (Rule-Based)**: "Enable server-side encryption (SSE) on S3 buckets"
- **After (AI-Enhanced)**: 
  ```
  To enable server-side encryption on S3 buckets:
  1. Navigate to AWS S3 Console → Select bucket → Properties → Default encryption
  2. Choose encryption type (AES-256 or AWS KMS)
  3. For AWS CLI: aws s3api put-bucket-encryption --bucket <bucket-name> --server-side-encryption-configuration '{"Rules":[{"ApplyServerSideEncryptionByDefault":{"SSEAlgorithm":"AES256"}}]}'
  4. Verify: aws s3api get-bucket-encryption --bucket <bucket-name>
  ```

### 2. Additional Findings
AI can identify:
- Complex security patterns not covered by rules
- Context-specific vulnerabilities
- Best practice violations
- Inter-service security concerns

### 3. Executive Summary
AI generates professional summaries that:
- Highlight key risks and priorities
- Provide strategic recommendations
- Explain business impact
- Suggest remediation roadmap

## Programmatic Usage

```python
from ai_agent import AIAgent
from config_parser import ConfigParser
from audit_engine import SecurityAuditEngine

# Initialize AI agent
ai_agent = AIAgent(provider='openai', model='gpt-4o-mini')

# Parse config
parser = ConfigParser()
config = parser.parse(Path("config.json"))

# Run rule-based audit
engine = SecurityAuditEngine()
results = engine.audit(config, "config.json")

# Enhance with AI
results['findings'] = ai_agent.enhance_recommendations(
    results['findings'],
    config
)

# Get AI executive summary
summary = ai_agent.generate_executive_summary(results)
```

## Cost Considerations

### OpenAI
- **gpt-4o-mini**: ~$0.15 per 1M input tokens, ~$0.60 per 1M output tokens
- Typical audit: ~$0.01-0.05 per configuration file

### Anthropic
- **claude-3-haiku**: ~$0.25 per 1M input tokens, ~$1.25 per 1M output tokens
- Typical audit: ~$0.02-0.08 per configuration file

*Costs are estimates and vary based on configuration complexity*

## Best Practices

1. **Start without AI**: Test with rule-based checks first
2. **Use AI for complex configs**: Enable AI for production or complex configurations
3. **Review AI recommendations**: Always review AI-generated recommendations
4. **Combine approaches**: Use both rule-based and AI for comprehensive coverage
5. **Monitor costs**: Track API usage if auditing many configurations

## Troubleshooting

### "AI agent not available"
```bash
pip install openai  # or anthropic
```

### "API key required"
Set environment variable:
```bash
export OPENAI_API_KEY="your-key"
```

### "AI analysis failed"
- Check API key is valid
- Verify internet connection
- Check API quota/limits
- Application will fallback to rule-based analysis

## Security & Privacy

- **API Keys**: Never commit API keys to version control
- **Data**: Configuration data is sent to AI provider API
- **Privacy**: Review provider's data usage policies
- **Sensitive Data**: Consider redacting sensitive information before AI analysis

## Future Enhancements

- Local LLM support (Ollama, LM Studio)
- Custom prompt templates
- Learning from past audits
- Multi-cloud provider support
- Automated remediation scripts generation

