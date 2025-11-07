# Web UI Quick Start Guide

## Starting the Web Application

### Step 1: Install Dependencies

```bash
pip install flask pyyaml reportlab
```

### Step 2: Start the Web Server

```bash
python app.py
```

### Step 3: Open in Browser

Navigate to: **http://127.0.0.1:5000**

## Using the Web Interface

### 1. Upload Configuration File
- Click "Choose File" and select your JSON or YAML configuration file
- Supported formats: `.json`, `.yaml`, `.yml`

### 2. Select Security Standard
- Choose from: AWS CIS Benchmark, NIST, PCI DSS, or All Standards

### 3. Enable AI (Optional)
- Check "Enable AI-Powered Analysis" for enhanced recommendations
- Select AI provider (OpenAI or Anthropic)
- Optionally specify a model name

### 4. Run Audit
- Click "Run Security Audit" button
- Wait for processing (shows loading indicator)

### 5. View Results
- Results display on the page with:
  - Compliance score
  - Executive summary (AI-generated if enabled)
  - Findings organized by severity
  - Detailed remediation steps

### 6. Download PDF Report
- Click "📥 Download PDF Report" button
- PDF report will be downloaded to your computer

## Features

✅ **Simple Upload**: Drag and drop or click to upload  
✅ **Real-time Results**: See results instantly on the page  
✅ **AI Integration**: Optional AI-powered analysis  
✅ **PDF Download**: One-click PDF report download  
✅ **Responsive Design**: Works on desktop and mobile  
✅ **User-Friendly**: Clean, modern interface  

## Troubleshooting

### Port Already in Use
If port 5000 is busy, edit `app.py` and change:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```
to a different port (e.g., `port=5001`)

### AI Not Working
- Ensure API keys are set: `OPENAI_API_KEY` or `ANTHROPIC_API_KEY`
- Install AI packages: `pip install openai` or `pip install anthropic`

### File Upload Errors
- Check file size (max 16MB)
- Ensure file is valid JSON or YAML format
- Check file extension (.json, .yaml, .yml)

## Command Line vs Web UI

| Feature | Command Line | Web UI |
|---------|-------------|--------|
| File Upload | File path argument | Drag & drop interface |
| Results Display | Terminal output | Interactive web page |
| PDF Download | Automatic | Button click |
| AI Options | Command flags | Checkboxes & dropdowns |
| Best For | Automation, CI/CD | Interactive use, demos |

## Security Notes

- The web server runs locally by default (127.0.0.1)
- Uploaded files are stored temporarily and cleaned up
- For production use, add authentication and HTTPS
- Don't expose the server to the internet without security measures

