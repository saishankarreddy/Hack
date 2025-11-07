"""
Configuration File Parser
Handles parsing of JSON and YAML configuration files
"""

import json
import yaml
from pathlib import Path
from typing import Dict, Any


class ConfigParser:
    """Parser for cloud configuration files"""
    
    def __init__(self):
        self.supported_formats = ['.json', '.yaml', '.yml']
    
    def parse(self, file_path: Path) -> Dict[str, Any]:
        """
        Parse configuration file based on extension
        
        Args:
            file_path: Path to configuration file
            
        Returns:
            Parsed configuration data as dictionary
        """
        suffix = file_path.suffix.lower()
        
        if suffix not in self.supported_formats:
            raise ValueError(
                f"Unsupported file format: {suffix}. "
                f"Supported formats: {', '.join(self.supported_formats)}"
            )
        
        with open(file_path, 'r', encoding='utf-8') as f:
            if suffix == '.json':
                return json.load(f)
            elif suffix in ['.yaml', '.yml']:
                return yaml.safe_load(f)
    
    def validate_structure(self, config_data: Dict[str, Any]) -> bool:
        """
        Validate basic structure of configuration data
        
        Args:
            config_data: Configuration data dictionary
            
        Returns:
            True if structure is valid
        """
        if not isinstance(config_data, dict):
            return False
        return True

