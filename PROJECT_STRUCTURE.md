# Project Structure

## Overview
Complete Python application for Cloud Security Configuration Audit and Recommendations.

## Files and Directories

```
hackathon/
│
├── main.py                          # Main application entry point
├── config_parser.py                 # JSON/YAML configuration file parser
├── audit_engine.py                  # Security audit engine with compliance checks
├── report_generator.py              # Text and PDF report generation
├── example_usage.py                 # Example usage script
│
├── requirements.txt                 # Python dependencies
├── README.md                        # Main documentation
├── QUICKSTART.md                    # Quick start guide
├── PROJECT_STRUCTURE.md             # This file
├── .gitignore                       # Git ignore rules
│
└── sample_configs/                  # Sample configuration files
    ├── aws_config_good.json         # Example secure configuration
    ├── aws_config_vulnerable.json   # Example vulnerable configuration
    └── aws_config_sample.yaml       # YAML format example
```

## Key Components

### 1. Main Application (`main.py`)
- Command-line interface
- Argument parsing
- Orchestrates audit workflow
- Displays summary statistics

### 2. Configuration Parser (`config_parser.py`)
- Supports JSON and YAML formats
- Validates file structure
- Handles parsing errors gracefully

### 3. Audit Engine (`audit_engine.py`)
- Implements multiple compliance standards:
  - AWS CIS Benchmark (13 rules)
  - NIST Cybersecurity Framework (3 rules)
  - PCI DSS (2 rules)
- Checks for:
  - IAM password policies
  - S3 bucket security
  - CloudTrail logging
  - EC2 security groups
  - RDS encryption and access
  - Load balancer configurations
- Calculates compliance scores
- Generates detailed findings

### 4. Report Generator (`report_generator.py`)
- Text report generation (.txt)
- PDF report generation (.pdf)
- Formatted output with:
  - Executive summary
  - Findings by severity
  - Remediation steps
  - Recommendations

### 5. Sample Configurations (`sample_configs/`)
- `aws_config_good.json`: Demonstrates secure configuration
- `aws_config_vulnerable.json`: Shows common security issues
- `aws_config_sample.yaml`: YAML format example

## Features

✅ Multi-standard compliance auditing  
✅ Multiple output formats (text, PDF)  
✅ Comprehensive security checks  
✅ Detailed findings with remediation  
✅ Flexible input formats (JSON, YAML)  
✅ Command-line and programmatic interfaces  
✅ Sample data included  

## Usage

### Command Line
```bash
python main.py <config_file> [options]
```

### Programmatic
```python
from config_parser import ConfigParser
from audit_engine import SecurityAuditEngine
from report_generator import ReportGenerator

# Parse config
parser = ConfigParser()
config = parser.parse(Path("config.json"))

# Audit
engine = SecurityAuditEngine(standard='aws_cis')
results = engine.audit(config, "config.json")

# Generate report
generator = ReportGenerator()
generator.generate_text_report(results, "report.txt")
```

## Compliance Standards

### AWS CIS Benchmark
- 13 security checks covering IAM, S3, CloudTrail, EC2, and RDS

### NIST Cybersecurity Framework
- Access control policies
- Encryption in transit and at rest

### PCI DSS
- Cardholder data protection
- Access restrictions

## Extensibility

The application is designed to be easily extended:
- Add new compliance standards in `audit_engine.py`
- Add new security checks following the existing pattern
- Customize report formats in `report_generator.py`
- Add support for other cloud providers (Azure, GCP)

