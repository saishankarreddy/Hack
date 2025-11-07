"""
Configuration helper for API keys
Allows loading API keys from environment variables or config file
"""

import os
from pathlib import Path


def get_api_key(provider='openai'):
    """
    Get API key from environment variable or config file
    
    Args:
        provider: 'openai' or 'anthropic'
        
    Returns:
        API key string or None
    """
    # Try environment variable first (most secure)
    if provider == 'openai':
        api_key = os.getenv('OPENAI_API_KEY')
    elif provider == 'anthropic':
        api_key = os.getenv('ANTHROPIC_API_KEY')
    else:
        api_key = None
    
    # If not found, try config file (less secure, but convenient)
    if not api_key:
        config_file = Path('.api_keys')
        if config_file.exists():
            try:
                with open(config_file, 'r') as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith('#'):
                            if provider == 'openai' and line.startswith('OPENAI_API_KEY='):
                                api_key = line.split('=', 1)[1].strip()
                                break
                            elif provider == 'anthropic' and line.startswith('ANTHROPIC_API_KEY='):
                                api_key = line.split('=', 1)[1].strip()
                                break
            except Exception:
                pass
    
    return api_key


def set_api_key(api_key, provider='openai'):
    """
    Set API key in config file (for convenience)
    Note: This is less secure than environment variables
    
    Args:
        api_key: API key string
        provider: 'openai' or 'anthropic'
    """
    config_file = Path('.api_keys')
    
    # Read existing config if it exists
    lines = []
    if config_file.exists():
        try:
            with open(config_file, 'r') as f:
                lines = f.readlines()
        except Exception:
            lines = []
    
    # Update or add the API key
    key_name = f'{provider.upper()}_API_KEY'
    found = False
    updated_lines = []
    
    for line in lines:
        if line.strip().startswith(f'{key_name}='):
            updated_lines.append(f'{key_name}={api_key}\n')
            found = True
        else:
            updated_lines.append(line)
    
    if not found:
        updated_lines.append(f'{key_name}={api_key}\n')
    
    # Write back
    try:
        with open(config_file, 'w') as f:
            f.writelines(updated_lines)
        # Set restrictive permissions (Unix-like systems)
        try:
            os.chmod(config_file, 0o600)
        except:
            pass  # Windows doesn't support chmod
        return True
    except Exception as e:
        print(f"Warning: Could not save API key to config file: {e}")
        return False

