# Quick Start Guide

## Installation

1. **Install Python dependencies**:
```bash
pip install -r requirements.txt
```

## Running Your First Audit

### Step 1: Test with Sample Vulnerable Configuration

```bash
python main.py sample_configs/aws_config_vulnerable.json
```

This will generate:
- `audit_report.txt` - Text format report
- `audit_report.pdf` - PDF format report

### Step 2: Review the Report

Open `audit_report.txt` to see:
- Executive summary with compliance score
- Detailed findings organized by severity
- Remediation steps for each issue

### Step 3: Test with Secure Configuration

```bash
python main.py sample_configs/aws_config_good.json
```

Compare the results - the secure configuration should have fewer findings.

## Common Use Cases

### Audit Your Own Configuration File

```bash
python main.py path/to/your/config.json --output my_audit
```

### Generate Only Text Report

```bash
python main.py sample_configs/aws_config_vulnerable.json --format text
```

### Generate Only PDF Report

```bash
python main.py sample_configs/aws_config_vulnerable.json --format pdf
```

### Audit Against All Standards

```bash
python main.py sample_configs/aws_config_vulnerable.json --standard all
```

### Audit YAML Configuration

```bash
python main.py sample_configs/aws_config_sample.yaml
```

## Understanding the Output

### Compliance Score
- **90-100%**: Excellent - Configuration is mostly compliant
- **70-89%**: Good - Some issues need attention
- **50-69%**: Fair - Multiple security concerns
- **0-49%**: Poor - Significant security risks

### Severity Levels
- **CRITICAL**: Immediate action required - poses significant security risk
- **HIGH**: Address within 7 days - important security concern
- **MEDIUM**: Address within 30 days - moderate security concern
- **LOW**: Address when possible - minor security concern

## Programmatic Usage

See `example_usage.py` for examples of using the audit system programmatically:

```bash
python example_usage.py
```

## Troubleshooting

### ModuleNotFoundError: No module named 'yaml'
```bash
pip install pyyaml
```

### ModuleNotFoundError: No module named 'reportlab'
```bash
pip install reportlab
```

### File not found error
- Ensure the configuration file path is correct
- Use relative paths from the project root
- Check file extension (.json or .yaml)

## Next Steps

1. Create your own configuration files following the format in `sample_configs/`
2. Integrate into your CI/CD pipeline for automated audits
3. Schedule regular audits to maintain compliance
4. Extend the audit rules for your specific requirements

