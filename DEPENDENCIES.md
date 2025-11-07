# Complete Dependencies List

## Installation Guide

### Quick Install (All Dependencies)

```bash
pip install -r requirements.txt
```

### Required Dependencies (Minimum)

These are **essential** for the application to work:

```bash
pip install flask>=3.0.0 pyyaml>=6.0.1 reportlab>=4.0.0
```

**What they do:**
- **flask**: Web framework for the user interface
- **pyyaml**: Parses YAML configuration files
- **reportlab**: Generates PDF reports

### Optional Dependencies (Recommended)

```bash
pip install ruamel.yaml>=0.18.0 colorama>=0.4.6
```

**What they do:**
- **ruamel.yaml**: Enhanced YAML parsing (better than pyyaml for complex files)
- **colorama**: Colored terminal output for better readability

### AI Dependencies (For AI Features)

To enable AI-powered analysis:

```bash
# For OpenAI (recommended)
pip install openai>=1.0.0

# OR for Anthropic Claude
pip install anthropic>=0.18.0

# OR install both
pip install openai>=1.0.0 anthropic>=0.18.0
```

**What they do:**
- **openai**: Enables OpenAI GPT models for AI analysis
- **anthropic**: Enables Anthropic Claude models for AI analysis

## Complete Installation Command

### Option 1: Install Everything (Recommended)
```bash
pip install flask pyyaml reportlab ruamel.yaml colorama openai
```

### Option 2: Install Step by Step

```bash
# Step 1: Core dependencies
pip install flask pyyaml reportlab

# Step 2: Optional enhancements
pip install ruamel.yaml colorama

# Step 3: AI support (if you have API key)
pip install openai
```

## Dependency Breakdown

| Package | Version | Required | Purpose |
|---------|---------|----------|---------|
| flask | >=3.0.0 | ✅ Yes | Web interface |
| pyyaml | >=6.0.1 | ✅ Yes | YAML file parsing |
| reportlab | >=4.0.0 | ✅ Yes | PDF generation |
| ruamel.yaml | >=0.18.0 | ⚠️ Optional | Enhanced YAML parsing |
| colorama | >=0.4.6 | ⚠️ Optional | Terminal colors |
| openai | >=1.0.0 | ⚠️ Optional | AI features (OpenAI) |
| anthropic | >=0.18.0 | ⚠️ Optional | AI features (Claude) |

## Verify Installation

After installing, verify with:

```bash
python -c "import flask, yaml, reportlab; print('✅ Core dependencies installed!')"
```

For AI:
```bash
python -c "import openai; print('✅ OpenAI installed!')"
```

## Troubleshooting

### If pip install fails:
```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Then install dependencies
pip install -r requirements.txt
```

### If you get permission errors:
```bash
# Use --user flag
pip install --user -r requirements.txt
```

### For virtual environment (recommended):
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Current Status

Based on your setup:
- ✅ API key configured
- ⚠️ Need to install: `openai` package
- ✅ Core dependencies should be installed

## Quick Install Command for Your Setup

Since you have the API key, install everything:

```bash
pip install flask pyyaml reportlab openai
```

This will give you:
- Web UI functionality
- Configuration file parsing
- PDF report generation
- AI-powered analysis

