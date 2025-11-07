# AI Agent for Cloud Security Configuration Audit and Recommendations

A comprehensive Python application that automatically audits cloud security configurations against industry-standard compliance frameworks and generates detailed security reports with remediation recommendations. **Now with AI-powered intelligent analysis!**

## Features

- 🤖 **AI-Powered Analysis**: Optional LLM integration for intelligent security analysis and context-aware recommendations
- 🔍 **Multi-Standard Compliance Auditing**: Supports AWS CIS Benchmark, NIST Cybersecurity Framework, and PCI DSS
- 📄 **Multiple Output Formats**: Generate reports in both text (.txt) and PDF formats
- 🛡️ **Comprehensive Security Checks**: Audits IAM, S3, EC2, RDS, CloudTrail, and Load Balancer configurations
- 📊 **Detailed Findings**: Categorizes findings by severity (CRITICAL, HIGH, MEDIUM, LOW)
- 🔧 **Actionable Remediation**: Provides specific remediation steps for each finding (enhanced with AI)
- 📁 **Flexible Input**: Supports JSON and YAML configuration files
- 🔄 **Hybrid Approach**: Combines rule-based checks with AI analysis for comprehensive coverage

## Installation

1. **Clone or download this repository**

2. **Install Python dependencies**:
```bash
pip install -r requirements.txt
```

## Web Interface 🖥️

The application includes a **user-friendly web interface**!

### Start Web Server

```bash
python app.py
```

Then open your browser and navigate to: **http://127.0.0.1:5000**

### Web UI Features

- 📤 **Simple File Upload**: Drag and drop or click to upload configuration files
- 📊 **Interactive Results**: View audit results directly on the web page
- 🤖 **AI Integration**: Enable AI-powered analysis with checkboxes
- 📥 **PDF Download**: One-click download of PDF reports
- 🎨 **Modern Design**: Clean, responsive interface

See [WEB_UI_GUIDE.md](WEB_UI_GUIDE.md) for detailed web interface instructions.

---

## Command Line Usage

### Basic Usage

Audit a configuration file and generate both text and PDF reports:
```bash
python main.py sample_configs/aws_config_vulnerable.json
```

### Advanced Usage

**Generate only text report**:
```bash
python main.py sample_configs/aws_config_vulnerable.json --format text
```

**Generate only PDF report**:
```bash
python main.py sample_configs/aws_config_vulnerable.json --format pdf
```

**Specify output file name**:
```bash
python main.py sample_configs/aws_config_vulnerable.json --output my_audit_report
```

**Audit against specific compliance standard**:
```bash
python main.py sample_configs/aws_config_vulnerable.json --standard aws_cis
python main.py sample_configs/aws_config_vulnerable.json --standard nist
python main.py sample_configs/aws_config_vulnerable.json --standard pci_dss
python main.py sample_configs/aws_config_vulnerable.json --standard all
```

**Audit YAML configuration file**:
```bash
python main.py sample_configs/aws_config_sample.yaml
```

**Enable AI-powered analysis** (requires API key):
```bash
# With OpenAI (default)
python main.py sample_configs/aws_config_vulnerable.json --ai

# With Anthropic Claude
python main.py sample_configs/aws_config_vulnerable.json --ai --ai-provider anthropic

# Specify AI model
python main.py sample_configs/aws_config_vulnerable.json --ai --ai-model gpt-4
```

> **Note**: AI features are optional. The application works perfectly without AI using rule-based checks. See [AI_AGENT_GUIDE.md](AI_AGENT_GUIDE.md) for AI setup instructions.

## Configuration File Format

The application expects cloud configuration files in JSON or YAML format. See `sample_configs/` directory for examples.

### Supported Configuration Sections

- **IAM**: Password policies, IAM policies
- **S3**: Bucket versioning, encryption, public access settings
- **CloudTrail**: Logging and validation settings
- **EC2**: Security group rules and port configurations
- **RDS**: Database encryption and public access settings
- **ELB**: Load balancer listeners and protocols

### Example Configuration Structure

```json
{
  "iam": {
    "password_policy": {
      "minimum_password_length": 14,
      "require_uppercase_characters": true,
      "require_lowercase_characters": true,
      "require_numbers": true
    }
  },
  "s3": {
    "buckets": [
      {
        "name": "my-bucket",
        "versioning": {"enabled": true},
        "encryption": {"enabled": true},
        "public_access_block": {
          "block_public_acls": true,
          "block_public_policy": true
        }
      }
    ]
  }
}
```

## Security Standards

### AWS CIS Benchmark
- IAM password policy requirements
- S3 bucket security configurations
- CloudTrail logging and validation
- EC2 security group best practices
- RDS encryption and access controls

### NIST Cybersecurity Framework
- Access control policies
- Encryption in transit and at rest
- System integrity checks

### PCI DSS
- Cardholder data encryption
- Access restrictions for sensitive data

## Report Output

Reports include:
- **Executive Summary**: High-level overview with compliance score
- **Detailed Findings**: Organized by severity with descriptions
- **Remediation Steps**: Specific actions to fix each issue
- **Recommendations**: Best practices and next steps

## Sample Files

The `sample_configs/` directory contains:
- `aws_config_good.json`: Example of a secure configuration
- `aws_config_vulnerable.json`: Example with multiple security issues
- `aws_config_sample.yaml`: YAML format example

## Project Structure

```
.
├── main.py                 # Main application entry point
├── config_parser.py        # Configuration file parser (JSON/YAML)
├── audit_engine.py         # Security audit engine with compliance checks
├── ai_agent.py             # AI-powered analysis and recommendations (optional)
├── report_generator.py     # Report generation (text and PDF)
├── requirements.txt        # Python dependencies
├── README.md              # Main documentation
├── AI_AGENT_GUIDE.md      # AI agent setup and usage guide
├── QUICKSTART.md          # Quick start guide
└── sample_configs/        # Sample configuration files
    ├── aws_config_good.json
    ├── aws_config_vulnerable.json
    └── aws_config_sample.yaml
```

## Example Output

```
================================================================================
CLOUD SECURITY CONFIGURATION AUDIT REPORT
================================================================================

Configuration File: aws_config_vulnerable.json
Audit Date: 2024-01-15T10:30:00
Security Standard: AWS_CIS
Total Checks Performed: 12
Compliance Score: 25.0%

EXECUTIVE SUMMARY
--------------------------------------------------------------------------------
Critical Findings: 4
High Findings: 3
Medium Findings: 3
Low Findings: 0

CRITICAL SEVERITY FINDINGS (4)
================================================================================

[1] CIS-2.2: Ensure S3 bucket encryption is enabled
    Standard: AWS_CIS
    Category: S3
    Resource: S3 Buckets: public-data-bucket, sensitive-data-bucket
    Status: NON_COMPLIANT
    Description: S3 buckets without encryption: public-data-bucket, sensitive-data-bucket
    Remediation: Enable server-side encryption (SSE) on S3 buckets
...
```

## Requirements

- Python 3.7 or higher
- See `requirements.txt` for package dependencies

## Contributing

Feel free to extend this application with:
- Additional compliance standards (SOC 2, HIPAA, etc.)
- More cloud providers (Azure, GCP)
- Enhanced reporting features
- Integration with cloud APIs for live audits

## License

This project is provided as-is for educational and demonstration purposes.

## Support

For issues or questions, please review the sample configuration files and ensure your input files match the expected format.

