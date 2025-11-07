# Quick Test Script for API Key

from ai_agent import AIAgent
from config_parser import ConfigParser
from pathlib import Path

print("Testing API Key Configuration...")
print("="*50)

try:
    # Initialize AI Agent
    print("\n1. Initializing AI Agent...")
    agent = AIAgent(provider='openai')
    print("   ✅ AI Agent initialized successfully!")
    
    # Test with a simple config
    print("\n2. Testing with sample configuration...")
    parser = ConfigParser()
    config = parser.parse(Path("sample_configs/aws_config_good.json"))
    
    print("   ✅ Configuration parsed successfully!")
    
    print("\n3. Testing AI analysis...")
    analysis = agent.analyze_configuration(config, "test_config.json")
    print("   ✅ AI analysis completed!")
    print(f"   Found {len(analysis.get('findings', []))} AI-identified findings")
    
    print("\n" + "="*50)
    print("✅ All tests passed! Your API key is working correctly.")
    print("\nYou can now use AI features:")
    print("  - Command line: python main.py config.json --ai")
    print("  - Web UI: Enable AI checkbox in the interface")
    
except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    print("\nTroubleshooting:")
    print("1. Check that your API key is correct")
    print("2. Verify OpenAI package is installed: pip install openai")
    print("3. Check your OpenAI account has credits")

