#!/usr/bin/env python3
"""
Quick script to set up API key for the Cloud Security Audit application
"""

import sys
from api_config import set_api_key

def main():
    print("="*60)
    print("API Key Setup for Cloud Security Audit")
    print("="*60)
    print()
    
    provider = input("Select provider (openai/anthropic) [openai]: ").strip().lower() or 'openai'
    
    if provider not in ['openai', 'anthropic']:
        print("Error: Invalid provider. Use 'openai' or 'anthropic'")
        sys.exit(1)
    
    print(f"\nEnter your {provider.upper()} API key:")
    print("(The key will be saved to .api_keys file)")
    api_key = input("API Key: ").strip()
    
    if not api_key:
        print("Error: API key cannot be empty")
        sys.exit(1)
    
    if set_api_key(api_key, provider):
        print(f"\n✅ API key saved successfully!")
        print(f"\nYou can now use the application with AI features.")
        print(f"\nTo use it:")
        print(f"  - Command line: python main.py config.json --ai")
        print(f"  - Web UI: Enable AI checkbox in the web interface")
        print(f"\n⚠️  Security Note: The .api_keys file contains sensitive information.")
        print(f"   Make sure to add it to .gitignore if using version control.")
    else:
        print("\n❌ Failed to save API key. Please check file permissions.")
        sys.exit(1)

if __name__ == '__main__':
    main()

