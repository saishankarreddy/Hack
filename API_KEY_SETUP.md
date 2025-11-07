# API Key Setup Instructions

## Your API Key Has Been Configured! ✅

Your OpenAI API key has been saved to `.api_keys` file.

## How to Use

### Option 1: Using Config File (Current Setup)
The API key is already saved in `.api_keys`. The application will automatically use it.

**Test it:**
```bash
python main.py sample_configs/aws_config_vulnerable.json --ai
```

### Option 2: Environment Variable (More Secure - Recommended)

**Windows PowerShell:**
```powershell
$env:OPENAI_API_KEY="sk-3TO3YysMGbiYUcmVLAelaA"
```

**Windows Command Prompt:**
```cmd
set OPENAI_API_KEY=sk-3TO3YysMGbiYUcmVLAelaA
```

**Linux/Mac:**
```bash
export OPENAI_API_KEY="sk-3TO3YysMGbiYUcmVLAelaA"
```

**To make it permanent (Windows):**
1. Right-click "This PC" → Properties
2. Advanced System Settings → Environment Variables
3. Add new User Variable:
   - Name: `OPENAI_API_KEY`
   - Value: `sk-3TO3YysMGbiYUcmVLAelaA`

## Testing the Setup

### Command Line:
```bash
python main.py sample_configs/aws_config_vulnerable.json --ai
```

### Web UI:
1. Start server: `python app.py`
2. Open browser: http://127.0.0.1:5000
3. Upload a config file
4. Check "Enable AI-Powered Analysis"
5. Click "Run Security Audit"

## Security Notes

⚠️ **Important Security Reminders:**

1. **Never commit API keys to Git**
   - The `.api_keys` file is already in `.gitignore`
   - Never share your API key publicly

2. **Environment Variables are More Secure**
   - They don't leave files on disk
   - Recommended for production use

3. **Rotate Keys if Exposed**
   - If you suspect your key was exposed, regenerate it at https://platform.openai.com/api-keys

4. **Monitor Usage**
   - Check your OpenAI usage dashboard regularly
   - Set up billing alerts

## Troubleshooting

### "API key required" error
- Check that the API key is correct
- Verify environment variable is set (if using that method)
- Check `.api_keys` file exists and has correct format

### "Invalid API key" error
- Verify the key starts with `sk-`
- Check for extra spaces or characters
- Ensure you have credits/quota on your OpenAI account

## Next Steps

1. ✅ API key is configured
2. Install OpenAI package: `pip install openai`
3. Test with: `python main.py sample_configs/aws_config_vulnerable.json --ai`
4. Enjoy AI-powered security audits!

