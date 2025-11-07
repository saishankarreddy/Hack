"""
Security Audit Engine
Performs security audits against various compliance standards
"""

import re
from typing import Dict, List, Any, Optional
from datetime import datetime


class SecurityAuditEngine:
    """Main security audit engine"""
    
    def __init__(self, standard: str = 'aws_cis'):
        """
        Initialize audit engine
        
        Args:
            standard: Security standard to check against
                     ('aws_cis', 'nist', 'pci_dss', 'all')
        """
        self.standard = standard
        self.findings = []
        self.compliance_rules = self._load_compliance_rules()
    
    def _load_compliance_rules(self) -> Dict[str, List[Dict]]:
        """Load compliance rules based on selected standard"""
        rules = {}
        
        if self.standard in ['aws_cis', 'all']:
            rules['aws_cis'] = self._get_aws_cis_rules()
        
        if self.standard in ['nist', 'all']:
            rules['nist'] = self._get_nist_rules()
        
        if self.standard in ['pci_dss', 'all']:
            rules['pci_dss'] = self._get_pci_dss_rules()
        
        return rules
    
    def _get_aws_cis_rules(self) -> List[Dict]:
        """AWS CIS Benchmark rules"""
        return [
            {
                'id': 'CIS-1.1',
                'name': 'Ensure IAM password policy requires minimum length',
                'severity': 'HIGH',
                'check': self._check_password_policy_length,
                'category': 'IAM'
            },
            {
                'id': 'CIS-1.2',
                'name': 'Ensure IAM password policy requires uppercase letters',
                'severity': 'MEDIUM',
                'check': self._check_password_policy_uppercase,
                'category': 'IAM'
            },
            {
                'id': 'CIS-1.3',
                'name': 'Ensure IAM password policy requires lowercase letters',
                'severity': 'MEDIUM',
                'check': self._check_password_policy_lowercase,
                'category': 'IAM'
            },
            {
                'id': 'CIS-1.4',
                'name': 'Ensure IAM password policy requires numbers',
                'severity': 'MEDIUM',
                'check': self._check_password_policy_numbers,
                'category': 'IAM'
            },
            {
                'id': 'CIS-2.1',
                'name': 'Ensure S3 bucket versioning is enabled',
                'severity': 'HIGH',
                'check': self._check_s3_versioning,
                'category': 'S3'
            },
            {
                'id': 'CIS-2.2',
                'name': 'Ensure S3 bucket encryption is enabled',
                'severity': 'CRITICAL',
                'check': self._check_s3_encryption,
                'category': 'S3'
            },
            {
                'id': 'CIS-2.3',
                'name': 'Ensure S3 bucket public access is blocked',
                'severity': 'CRITICAL',
                'check': self._check_s3_public_access,
                'category': 'S3'
            },
            {
                'id': 'CIS-3.1',
                'name': 'Ensure CloudTrail is enabled',
                'severity': 'HIGH',
                'check': self._check_cloudtrail_enabled,
                'category': 'Logging'
            },
            {
                'id': 'CIS-3.2',
                'name': 'Ensure CloudTrail log file validation is enabled',
                'severity': 'MEDIUM',
                'check': self._check_cloudtrail_validation,
                'category': 'Logging'
            },
            {
                'id': 'CIS-4.1',
                'name': 'Ensure security groups restrict unnecessary ports',
                'severity': 'HIGH',
                'check': self._check_security_group_ports,
                'category': 'EC2'
            },
            {
                'id': 'CIS-4.2',
                'name': 'Ensure security groups do not allow 0.0.0.0/0',
                'severity': 'CRITICAL',
                'check': self._check_security_group_open_access,
                'category': 'EC2'
            },
            {
                'id': 'CIS-5.1',
                'name': 'Ensure RDS encryption is enabled',
                'severity': 'CRITICAL',
                'check': self._check_rds_encryption,
                'category': 'RDS'
            },
            {
                'id': 'CIS-5.2',
                'name': 'Ensure RDS public access is disabled',
                'severity': 'HIGH',
                'check': self._check_rds_public_access,
                'category': 'RDS'
            },
        ]
    
    def _get_nist_rules(self) -> List[Dict]:
        """NIST Cybersecurity Framework rules"""
        return [
            {
                'id': 'NIST-AC-1',
                'name': 'Ensure access control policies are defined',
                'severity': 'HIGH',
                'check': self._check_access_control_policies,
                'category': 'Access Control'
            },
            {
                'id': 'NIST-SI-2',
                'name': 'Ensure encryption in transit is enabled',
                'severity': 'HIGH',
                'check': self._check_encryption_transit,
                'category': 'System Integrity'
            },
            {
                'id': 'NIST-SI-3',
                'name': 'Ensure encryption at rest is enabled',
                'severity': 'CRITICAL',
                'check': self._check_encryption_rest,
                'category': 'System Integrity'
            },
        ]
    
    def _get_pci_dss_rules(self) -> List[Dict]:
        """PCI DSS compliance rules"""
        return [
            {
                'id': 'PCI-3.4',
                'name': 'Ensure cardholder data is encrypted',
                'severity': 'CRITICAL',
                'check': self._check_cardholder_data_encryption,
                'category': 'Data Protection'
            },
            {
                'id': 'PCI-7.1',
                'name': 'Ensure access to cardholder data is restricted',
                'severity': 'CRITICAL',
                'check': self._check_cardholder_data_access,
                'category': 'Access Control'
            },
        ]
    
    def audit(self, config_data: Dict[str, Any], config_file_name: str) -> Dict[str, Any]:
        """
        Perform security audit on configuration data
        
        Args:
            config_data: Parsed configuration data
            config_file_name: Name of the configuration file
            
        Returns:
            Audit results dictionary
        """
        self.findings = []
        
        # Run all compliance checks
        for standard, rules in self.compliance_rules.items():
            for rule in rules:
                try:
                    result = rule['check'](config_data)
                    if not result['compliant']:
                        finding = {
                            'rule_id': rule['id'],
                            'rule_name': rule['name'],
                            'severity': rule['severity'],
                            'category': rule['category'],
                            'status': 'NON_COMPLIANT',
                            'description': result.get('description', ''),
                            'resource': result.get('resource', 'Unknown'),
                            'remediation': result.get('remediation', ''),
                            'standard': standard.upper()
                        }
                        self.findings.append(finding)
                except Exception as e:
                    # Log error but continue with other checks
                    finding = {
                        'rule_id': rule['id'],
                        'rule_name': rule['name'],
                        'severity': 'LOW',
                        'category': rule['category'],
                        'status': 'ERROR',
                        'description': f'Error during check: {str(e)}',
                        'resource': 'Unknown',
                        'remediation': 'Review configuration file structure',
                        'standard': standard.upper()
                    }
                    self.findings.append(finding)
        
        # Calculate compliance score
        total_checks = sum(len(rules) for rules in self.compliance_rules.values())
        passed_checks = total_checks - len([f for f in self.findings if f['status'] == 'NON_COMPLIANT'])
        compliance_score = (passed_checks / total_checks * 100) if total_checks > 0 else 0
        
        return {
            'config_file': config_file_name,
            'audit_date': datetime.now().isoformat(),
            'standard': self.standard.upper(),
            'total_checks': total_checks,
            'findings': self.findings,
            'compliance_score': compliance_score,
            'summary': self._generate_summary()
        }
    
    def _generate_summary(self) -> Dict[str, int]:
        """Generate summary statistics"""
        summary = {
            'CRITICAL': 0,
            'HIGH': 0,
            'MEDIUM': 0,
            'LOW': 0,
            'ERROR': 0
        }
        for finding in self.findings:
            severity = finding['severity']
            if severity in summary:
                summary[severity] += 1
            if finding['status'] == 'ERROR':
                summary['ERROR'] += 1
        return summary
    
    # AWS CIS Check Functions
    def _check_password_policy_length(self, config: Dict) -> Dict:
        """Check IAM password minimum length"""
        iam = config.get('iam', {})
        password_policy = iam.get('password_policy', {})
        min_length = password_policy.get('minimum_password_length', 0)
        
        if min_length < 14:
            return {
                'compliant': False,
                'description': f'Password minimum length is {min_length}, should be at least 14',
                'resource': 'IAM Password Policy',
                'remediation': 'Update IAM password policy to require minimum length of 14 characters'
            }
        return {'compliant': True}
    
    def _check_password_policy_uppercase(self, config: Dict) -> Dict:
        """Check IAM password policy requires uppercase"""
        iam = config.get('iam', {})
        password_policy = iam.get('password_policy', {})
        require_uppercase = password_policy.get('require_uppercase_characters', False)
        
        if not require_uppercase:
            return {
                'compliant': False,
                'description': 'Password policy does not require uppercase characters',
                'resource': 'IAM Password Policy',
                'remediation': 'Enable require_uppercase_characters in IAM password policy'
            }
        return {'compliant': True}
    
    def _check_password_policy_lowercase(self, config: Dict) -> Dict:
        """Check IAM password policy requires lowercase"""
        iam = config.get('iam', {})
        password_policy = iam.get('password_policy', {})
        require_lowercase = password_policy.get('require_lowercase_characters', False)
        
        if not require_lowercase:
            return {
                'compliant': False,
                'description': 'Password policy does not require lowercase characters',
                'resource': 'IAM Password Policy',
                'remediation': 'Enable require_lowercase_characters in IAM password policy'
            }
        return {'compliant': True}
    
    def _check_password_policy_numbers(self, config: Dict) -> Dict:
        """Check IAM password policy requires numbers"""
        iam = config.get('iam', {})
        password_policy = iam.get('password_policy', {})
        require_numbers = password_policy.get('require_numbers', False)
        
        if not require_numbers:
            return {
                'compliant': False,
                'description': 'Password policy does not require numbers',
                'resource': 'IAM Password Policy',
                'remediation': 'Enable require_numbers in IAM password policy'
            }
        return {'compliant': True}
    
    def _check_s3_versioning(self, config: Dict) -> Dict:
        """Check S3 bucket versioning"""
        s3_buckets = config.get('s3', {}).get('buckets', [])
        non_compliant = []
        
        for bucket in s3_buckets:
            if not bucket.get('versioning', {}).get('enabled', False):
                non_compliant.append(bucket.get('name', 'Unknown'))
        
        if non_compliant:
            return {
                'compliant': False,
                'description': f'S3 buckets without versioning: {", ".join(non_compliant)}',
                'resource': f'S3 Buckets: {", ".join(non_compliant)}',
                'remediation': 'Enable versioning on S3 buckets to protect against accidental deletion'
            }
        return {'compliant': True}
    
    def _check_s3_encryption(self, config: Dict) -> Dict:
        """Check S3 bucket encryption"""
        s3_buckets = config.get('s3', {}).get('buckets', [])
        non_compliant = []
        
        for bucket in s3_buckets:
            encryption = bucket.get('encryption', {})
            if not encryption.get('enabled', False):
                non_compliant.append(bucket.get('name', 'Unknown'))
        
        if non_compliant:
            return {
                'compliant': False,
                'description': f'S3 buckets without encryption: {", ".join(non_compliant)}',
                'resource': f'S3 Buckets: {", ".join(non_compliant)}',
                'remediation': 'Enable server-side encryption (SSE) on S3 buckets'
            }
        return {'compliant': True}
    
    def _check_s3_public_access(self, config: Dict) -> Dict:
        """Check S3 bucket public access"""
        s3_buckets = config.get('s3', {}).get('buckets', [])
        non_compliant = []
        
        for bucket in s3_buckets:
            public_access = bucket.get('public_access_block', {})
            if not public_access.get('block_public_acls', True) or \
               not public_access.get('block_public_policy', True):
                non_compliant.append(bucket.get('name', 'Unknown'))
        
        if non_compliant:
            return {
                'compliant': False,
                'description': f'S3 buckets with public access: {", ".join(non_compliant)}',
                'resource': f'S3 Buckets: {", ".join(non_compliant)}',
                'remediation': 'Enable public access block on S3 buckets to prevent public exposure'
            }
        return {'compliant': True}
    
    def _check_cloudtrail_enabled(self, config: Dict) -> Dict:
        """Check CloudTrail is enabled"""
        cloudtrail = config.get('cloudtrail', {})
        if not cloudtrail.get('enabled', False):
            return {
                'compliant': False,
                'description': 'CloudTrail logging is not enabled',
                'resource': 'CloudTrail',
                'remediation': 'Enable CloudTrail to log API calls and monitor account activity'
            }
        return {'compliant': True}
    
    def _check_cloudtrail_validation(self, config: Dict) -> Dict:
        """Check CloudTrail log file validation"""
        cloudtrail = config.get('cloudtrail', {})
        if not cloudtrail.get('log_file_validation_enabled', False):
            return {
                'compliant': False,
                'description': 'CloudTrail log file validation is not enabled',
                'resource': 'CloudTrail',
                'remediation': 'Enable log file validation to detect tampering of log files'
            }
        return {'compliant': True}
    
    def _check_security_group_ports(self, config: Dict) -> Dict:
        """Check security group ports"""
        security_groups = config.get('ec2', {}).get('security_groups', [])
        risky_ports = [22, 3389, 3306, 5432, 1433]  # SSH, RDP, MySQL, PostgreSQL, MSSQL
        non_compliant = []
        
        for sg in security_groups:
            for rule in sg.get('ingress_rules', []):
                port = rule.get('port', 0)
                if port in risky_ports and rule.get('cidr', '') == '0.0.0.0/0':
                    non_compliant.append(f"{sg.get('name', 'Unknown')}:{port}")
        
        if non_compliant:
            return {
                'compliant': False,
                'description': f'Security groups with risky ports open: {", ".join(non_compliant)}',
                'resource': f'Security Groups: {", ".join(non_compliant)}',
                'remediation': 'Restrict access to risky ports (22, 3389, 3306, etc.) to specific IP ranges'
            }
        return {'compliant': True}
    
    def _check_security_group_open_access(self, config: Dict) -> Dict:
        """Check security groups don't allow 0.0.0.0/0"""
        security_groups = config.get('ec2', {}).get('security_groups', [])
        non_compliant = []
        
        for sg in security_groups:
            for rule in sg.get('ingress_rules', []):
                if rule.get('cidr', '') == '0.0.0.0/0':
                    non_compliant.append(sg.get('name', 'Unknown'))
                    break
        
        if non_compliant:
            return {
                'compliant': False,
                'description': f'Security groups allowing 0.0.0.0/0: {", ".join(non_compliant)}',
                'resource': f'Security Groups: {", ".join(non_compliant)}',
                'remediation': 'Remove 0.0.0.0/0 CIDR blocks and restrict to specific IP ranges'
            }
        return {'compliant': True}
    
    def _check_rds_encryption(self, config: Dict) -> Dict:
        """Check RDS encryption"""
        rds_instances = config.get('rds', {}).get('instances', [])
        non_compliant = []
        
        for instance in rds_instances:
            if not instance.get('storage_encrypted', False):
                non_compliant.append(instance.get('identifier', 'Unknown'))
        
        if non_compliant:
            return {
                'compliant': False,
                'description': f'RDS instances without encryption: {", ".join(non_compliant)}',
                'resource': f'RDS Instances: {", ".join(non_compliant)}',
                'remediation': 'Enable encryption at rest for RDS instances'
            }
        return {'compliant': True}
    
    def _check_rds_public_access(self, config: Dict) -> Dict:
        """Check RDS public access"""
        rds_instances = config.get('rds', {}).get('instances', [])
        non_compliant = []
        
        for instance in rds_instances:
            if instance.get('publicly_accessible', False):
                non_compliant.append(instance.get('identifier', 'Unknown'))
        
        if non_compliant:
            return {
                'compliant': False,
                'description': f'RDS instances with public access: {", ".join(non_compliant)}',
                'resource': f'RDS Instances: {", ".join(non_compliant)}',
                'remediation': 'Disable public access for RDS instances and use VPC endpoints'
            }
        return {'compliant': True}
    
    # NIST Check Functions
    def _check_access_control_policies(self, config: Dict) -> Dict:
        """Check access control policies"""
        iam = config.get('iam', {})
        policies = iam.get('policies', [])
        
        if len(policies) == 0:
            return {
                'compliant': False,
                'description': 'No IAM access control policies defined',
                'resource': 'IAM Policies',
                'remediation': 'Define and implement access control policies following least privilege principle'
            }
        return {'compliant': True}
    
    def _check_encryption_transit(self, config: Dict) -> Dict:
        """Check encryption in transit"""
        # Check for HTTPS/TLS usage
        elb = config.get('elb', {}).get('load_balancers', [])
        non_compliant = []
        
        for lb in elb:
            listeners = lb.get('listeners', [])
            has_https = any(l.get('protocol') == 'HTTPS' for l in listeners)
            if not has_https:
                non_compliant.append(lb.get('name', 'Unknown'))
        
        if non_compliant:
            return {
                'compliant': False,
                'description': f'Load balancers without HTTPS: {", ".join(non_compliant)}',
                'resource': f'Load Balancers: {", ".join(non_compliant)}',
                'remediation': 'Enable HTTPS/TLS encryption for all load balancers'
            }
        return {'compliant': True}
    
    def _check_encryption_rest(self, config: Dict) -> Dict:
        """Check encryption at rest"""
        # Combined check for S3, RDS, EBS
        issues = []
        
        # S3 encryption
        s3_buckets = config.get('s3', {}).get('buckets', [])
        for bucket in s3_buckets:
            if not bucket.get('encryption', {}).get('enabled', False):
                issues.append(f"S3:{bucket.get('name', 'Unknown')}")
        
        # RDS encryption
        rds_instances = config.get('rds', {}).get('instances', [])
        for instance in rds_instances:
            if not instance.get('storage_encrypted', False):
                issues.append(f"RDS:{instance.get('identifier', 'Unknown')}")
        
        if issues:
            return {
                'compliant': False,
                'description': f'Resources without encryption at rest: {", ".join(issues)}',
                'resource': f'Resources: {", ".join(issues)}',
                'remediation': 'Enable encryption at rest for all storage resources'
            }
        return {'compliant': True}
    
    # PCI DSS Check Functions
    def _check_cardholder_data_encryption(self, config: Dict) -> Dict:
        """Check cardholder data encryption"""
        # Similar to encryption at rest check
        return self._check_encryption_rest(config)
    
    def _check_cardholder_data_access(self, config: Dict) -> Dict:
        """Check cardholder data access restrictions"""
        # Check for public access to sensitive resources
        issues = []
        
        s3_buckets = config.get('s3', {}).get('buckets', [])
        for bucket in s3_buckets:
            public_access = bucket.get('public_access_block', {})
            if not public_access.get('block_public_acls', True):
                issues.append(f"S3:{bucket.get('name', 'Unknown')}")
        
        rds_instances = config.get('rds', {}).get('instances', [])
        for instance in rds_instances:
            if instance.get('publicly_accessible', False):
                issues.append(f"RDS:{instance.get('identifier', 'Unknown')}")
        
        if issues:
            return {
                'compliant': False,
                'description': f'Resources with unrestricted access to cardholder data: {", ".join(issues)}',
                'resource': f'Resources: {", ".join(issues)}',
                'remediation': 'Restrict access to cardholder data to authorized personnel only'
            }
        return {'compliant': True}

