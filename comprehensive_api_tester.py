#!/usr/bin/env python3
"""
🌐 COMPREHENSIVE API SECURITY TESTING MODULE
Standalone API testing with vulnerability detection and evidence collection
"""

import requests
import json
import time
from datetime import datetime
import os
from urllib.parse import urljoin, urlparse
import base64
import hashlib

class ComprehensiveAPITester:
    def __init__(self, base_url=None):
        self.base_url = base_url or "https://jsonplaceholder.typicode.com"
        self.results = []
        self.session = requests.Session()
        self.evidence_dir = "failure_artifacts/api_evidence"
        os.makedirs(self.evidence_dir, exist_ok=True)
        
        # Common headers for testing
        self.session.headers.update({
            'User-Agent': 'QA-Framework-API-Tester/1.0',
            'Accept': 'application/json',
            'Content-Type': 'application/json'
        })
    
    def log_result(self, test_name, status, details, response_time=0, evidence_path=None):
        """Log test result with evidence"""
        result = {
            'test_name': test_name,
            'status': status,
            'details': details,
            'response_time': response_time,
            'timestamp': datetime.now().isoformat(),
            'evidence_path': evidence_path
        }
        self.results.append(result)
        
        status_icon = "✅" if status == "PASS" else "❌" if status == "FAIL" else "⚠️"
        print(f"{status_icon} {test_name}: {details}")
    
    def save_evidence(self, test_name, data, evidence_type="json"):
        """Save test evidence"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{self.evidence_dir}/{test_name}_{timestamp}.{evidence_type}"
        
        try:
            if evidence_type == "json":
                with open(filename, 'w') as f:
                    json.dump(data, f, indent=2)
            else:
                with open(filename, 'w') as f:
                    f.write(str(data))
            return filename
        except Exception as e:
            print(f"⚠️ Could not save evidence: {e}")
            return None
    
    def test_endpoint_enumeration(self):
        """Test for endpoint enumeration vulnerabilities"""
        print("\n🔍 TESTING ENDPOINT ENUMERATION")
        
        common_endpoints = [
            "/admin", "/api", "/api/v1", "/api/v2", "/backup",
            "/config", "/debug", "/dev", "/test", "/staging",
            "/.env", "/robots.txt", "/sitemap.xml", "/.git/config",
            "/swagger", "/api-docs", "/graphql"
        ]
        
        found_endpoints = []
        
        for endpoint in common_endpoints:
            try:
                url = urljoin(self.base_url, endpoint)
                start_time = time.time()
                response = self.session.get(url, timeout=5)
                response_time = time.time() - start_time
                
                if response.status_code in [200, 301, 302, 403]:
                    found_endpoints.append({
                        'endpoint': endpoint,
                        'status': response.status_code,
                        'size': len(response.content)
                    })
                    
                    evidence = {
                        'url': url,
                        'status_code': response.status_code,
                        'headers': dict(response.headers),
                        'content_snippet': response.text[:500]
                    }
                    evidence_path = self.save_evidence(f"endpoint_enum_{endpoint.replace('/', '_')}", evidence)
                    
            except Exception as e:
                pass
        
        if found_endpoints:
            self.log_result(
                "API_Endpoint_Enumeration",
                "WARNING",
                f"Found {len(found_endpoints)} accessible endpoints: {[ep['endpoint'] for ep in found_endpoints]}",
                evidence_path=self.save_evidence("endpoint_enumeration", found_endpoints)
            )
        else:
            self.log_result("API_Endpoint_Enumeration", "PASS", "No sensitive endpoints exposed")
    
    def test_http_methods(self):
        """Test HTTP method vulnerabilities"""
        print("\n🔧 TESTING HTTP METHODS")
        
        methods = ["GET", "POST", "PUT", "DELETE", "PATCH", "HEAD", "OPTIONS", "TRACE"]
        method_results = {}
        
        for method in methods:
            try:
                start_time = time.time()
                response = self.session.request(method, self.base_url, timeout=5)
                response_time = time.time() - start_time
                
                method_results[method] = {
                    'status_code': response.status_code,
                    'allowed': response.status_code not in [405, 501],
                    'response_time': response_time
                }
                
            except Exception as e:
                method_results[method] = {'error': str(e)}
        
        dangerous_methods = ['TRACE', 'CONNECT']
        allowed_dangerous = [method for method in dangerous_methods if method_results.get(method, {}).get('allowed')]
        
        evidence_path = self.save_evidence("http_methods", method_results)
        
        if allowed_dangerous:
            self.log_result(
                "API_HTTP_Methods",
                "FAIL",
                f"Dangerous HTTP methods allowed: {allowed_dangerous}",
                evidence_path=evidence_path
            )
        else:
            self.log_result(
                "API_HTTP_Methods",
                "PASS",
                "No dangerous HTTP methods allowed",
                evidence_path=evidence_path
            )
    
    def test_injection_vulnerabilities(self):
        """Test for various injection vulnerabilities"""
        print("\n💉 TESTING INJECTION VULNERABILITIES")
        
        # SQL Injection payloads
        sql_payloads = [
            "' OR '1'='1",
            "'; DROP TABLE users; --",
            "' UNION SELECT NULL, version() --",
            "1' AND 1=1#",
            "1' AND 1=2#"
        ]
        
        # NoSQL Injection payloads
        nosql_payloads = [
            '{"$gt": ""}',
            '{"$ne": null}',
            '{"$regex": ".*"}'
        ]
        
        # Command Injection payloads
        command_payloads = [
            "; ls -la",
            "| whoami",
            "&& dir",
            "`id`"
        ]
        
        vulnerabilities = []
        
        # Test SQL injection
        for payload in sql_payloads:
            try:
                url = f"{self.base_url}/posts?id={payload}"
                response = self.session.get(url, timeout=5)
                
                error_indicators = ['sql', 'mysql', 'postgresql', 'oracle', 'syntax error', 'database']
                if any(indicator in response.text.lower() for indicator in error_indicators):
                    vulnerabilities.append(f"Potential SQL injection with payload: {payload}")
                    
            except Exception:
                pass
        
        # Test NoSQL injection
        for payload in nosql_payloads:
            try:
                response = self.session.post(
                    f"{self.base_url}/posts",
                    json={"query": payload},
                    timeout=5
                )
                
                if "mongo" in response.text.lower() or "nosql" in response.text.lower():
                    vulnerabilities.append(f"Potential NoSQL injection with payload: {payload}")
                    
            except Exception:
                pass
        
        evidence_path = self.save_evidence("injection_tests", {
            'sql_payloads_tested': sql_payloads,
            'nosql_payloads_tested': nosql_payloads,
            'vulnerabilities_found': vulnerabilities
        })
        
        if vulnerabilities:
            self.log_result(
                "API_Injection_Vulnerabilities",
                "FAIL",
                f"Found {len(vulnerabilities)} potential injection vulnerabilities",
                evidence_path=evidence_path
            )
        else:
            self.log_result(
                "API_Injection_Vulnerabilities",
                "PASS",
                "No injection vulnerabilities detected",
                evidence_path=evidence_path
            )
    
    def test_authentication_bypass(self):
        """Test authentication bypass techniques"""
        print("\n🔐 TESTING AUTHENTICATION BYPASS")
        
        bypass_attempts = []
        
        # Test path traversal
        traversal_paths = [
            "../admin",
            "../../admin",
            "/admin/../posts",
            "admin%2e%2e%2fposts"
        ]
        
        for path in traversal_paths:
            try:
                url = urljoin(self.base_url, path)
                response = self.session.get(url, timeout=5)
                
                if response.status_code == 200:
                    bypass_attempts.append({
                        'type': 'path_traversal',
                        'payload': path,
                        'status': response.status_code
                    })
            except Exception:
                pass
        
        # Test parameter pollution
        pollution_tests = [
            f"{self.base_url}/posts?user=admin&user=guest",
            f"{self.base_url}/posts?role=user&role=admin",
            f"{self.base_url}/posts?id=1&id=../../admin"
        ]
        
        for test_url in pollution_tests:
            try:
                response = self.session.get(test_url, timeout=5)
                if "admin" in response.text.lower():
                    bypass_attempts.append({
                        'type': 'parameter_pollution',
                        'url': test_url,
                        'status': response.status_code
                    })
            except Exception:
                pass
        
        evidence_path = self.save_evidence("auth_bypass", bypass_attempts)
        
        if bypass_attempts:
            self.log_result(
                "API_Authentication_Bypass",
                "FAIL",
                f"Found {len(bypass_attempts)} potential bypass methods",
                evidence_path=evidence_path
            )
        else:
            self.log_result(
                "API_Authentication_Bypass",
                "PASS",
                "No authentication bypass vulnerabilities detected",
                evidence_path=evidence_path
            )
    
    def test_rate_limiting_advanced(self):
        """Advanced rate limiting tests"""
        print("\n⏱️ TESTING ADVANCED RATE LIMITING")
        
        rate_limit_results = {
            'burst_test': [],
            'sustained_test': [],
            'ip_based': True,
            'endpoint_specific': {}
        }
        
        # Burst test - rapid requests
        start_time = time.time()
        for i in range(20):
            try:
                response = self.session.get(f"{self.base_url}/posts/1", timeout=2)
                rate_limit_results['burst_test'].append({
                    'request_num': i + 1,
                    'status_code': response.status_code,
                    'timestamp': time.time() - start_time
                })
                
                if response.status_code == 429:
                    break
                    
            except Exception as e:
                rate_limit_results['burst_test'].append({
                    'request_num': i + 1,
                    'error': str(e),
                    'timestamp': time.time() - start_time
                })
            
            time.sleep(0.05)  # 50ms between requests
        
        # Test different endpoints
        endpoints = ["/posts", "/users", "/comments"]
        for endpoint in endpoints:
            endpoint_results = []
            for i in range(10):
                try:
                    response = self.session.get(f"{self.base_url}{endpoint}", timeout=2)
                    endpoint_results.append(response.status_code)
                    if response.status_code == 429:
                        break
                except Exception:
                    pass
                time.sleep(0.1)
            
            rate_limit_results['endpoint_specific'][endpoint] = endpoint_results
        
        # Analyze results
        rate_limited = any(429 in results for results in rate_limit_results['endpoint_specific'].values())
        burst_rate_limited = any(r.get('status_code') == 429 for r in rate_limit_results['burst_test'])
        
        evidence_path = self.save_evidence("rate_limiting", rate_limit_results)
        
        if rate_limited or burst_rate_limited:
            self.log_result(
                "API_Advanced_Rate_Limiting",
                "PASS",
                "Rate limiting is active and effective",
                evidence_path=evidence_path
            )
        else:
            self.log_result(
                "API_Advanced_Rate_Limiting",
                "WARNING",
                "No rate limiting detected - potential DoS vulnerability",
                evidence_path=evidence_path
            )
    
    def test_data_exposure(self):
        """Test for sensitive data exposure"""
        print("\n📊 TESTING DATA EXPOSURE")
        
        exposure_findings = []
        
        # Test for common sensitive data patterns
        sensitive_patterns = [
            r'password.*[:=].*',
            r'api[_-]?key.*[:=].*',
            r'secret.*[:=].*',
            r'token.*[:=].*',
            r'credit[_-]?card.*[:=].*',
            r'ssn.*[:=].*',
            r'social[_-]?security.*[:=].*'
        ]
        
        try:
            response = self.session.get(self.base_url, timeout=10)
            content = response.text.lower()
            
            import re
            for pattern in sensitive_patterns:
                matches = re.findall(pattern, content)
                if matches:
                    exposure_findings.extend(matches)
        except Exception:
            pass
        
        # Test for stack traces and debug information
        debug_indicators = [
            'stack trace', 'traceback', 'exception', 'debug mode',
            'development mode', 'error details', 'file not found'
        ]
        
        try:
            # Try to trigger an error
            response = self.session.get(f"{self.base_url}/nonexistent-endpoint-12345", timeout=5)
            error_content = response.text.lower()
            
            for indicator in debug_indicators:
                if indicator in error_content:
                    exposure_findings.append(f"Debug information: {indicator}")
        except Exception:
            pass
        
        evidence_path = self.save_evidence("data_exposure", {
            'sensitive_patterns_found': exposure_findings,
            'patterns_tested': sensitive_patterns,
            'debug_indicators': debug_indicators
        })
        
        if exposure_findings:
            self.log_result(
                "API_Data_Exposure",
                "FAIL",
                f"Found {len(exposure_findings)} potential data exposures",
                evidence_path=evidence_path
            )
        else:
            self.log_result(
                "API_Data_Exposure",
                "PASS",
                "No sensitive data exposure detected",
                evidence_path=evidence_path
            )
    
    def run_comprehensive_tests(self):
        """Run all comprehensive API tests"""
        print("🚀 STARTING COMPREHENSIVE API SECURITY TESTING")
        print("=" * 60)
        print(f"Target: {self.base_url}")
        print("=" * 60)
        
        start_time = time.time()
        
        # Run all tests
        self.test_endpoint_enumeration()
        self.test_http_methods()
        self.test_injection_vulnerabilities()
        self.test_authentication_bypass()
        self.test_rate_limiting_advanced()
        self.test_data_exposure()
        
        total_time = time.time() - start_time
        
        # Generate summary
        print("\n" + "=" * 60)
        print("📊 TEST SUMMARY")
        print("=" * 60)
        
        total_tests = len(self.results)
        passed = len([r for r in self.results if r['status'] == 'PASS'])
        failed = len([r for r in self.results if r['status'] == 'FAIL'])
        warnings = len([r for r in self.results if r['status'] == 'WARNING'])
        
        print(f"Total Tests: {total_tests}")
        print(f"✅ Passed: {passed}")
        print(f"❌ Failed: {failed}")
        print(f"⚠️ Warnings: {warnings}")
        print(f"⏱️ Total Time: {total_time:.2f}s")
        
        # Save comprehensive report
        report_path = self.save_evidence("comprehensive_api_test_report", {
            'summary': {
                'total_tests': total_tests,
                'passed': passed,
                'failed': failed,
                'warnings': warnings,
                'total_time': total_time,
                'target_url': self.base_url
            },
            'detailed_results': self.results
        })
        
        print(f"📋 Comprehensive report saved: {report_path}")
        
        return self.results

if __name__ == "__main__":
    import sys
    
    # Allow custom URL from command line
    target_url = sys.argv[1] if len(sys.argv) > 1 else "https://jsonplaceholder.typicode.com"
    
    tester = ComprehensiveAPITester(target_url)
    results = tester.run_comprehensive_tests()
    
    # Exit with appropriate code
    failed_tests = [r for r in results if r['status'] == 'FAIL']
    sys.exit(1 if failed_tests else 0)
