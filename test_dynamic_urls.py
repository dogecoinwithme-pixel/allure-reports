#!/usr/bin/env python3
"""
🌐 DYNAMIC URL TESTING DEMO
Test any websites you want with the Ultimate QA Testing Suite
"""

from ultimate_testing_suite import UltimateQATester

def main():
    print("🌐 DYNAMIC URL TESTING - TEST ANY WEBSITE")
    print("=" * 60)
    
    # Create the tester
    tester = UltimateQATester()
    
    # Example 1: Test your specific websites
    print("\n🎯 TESTING YOUR WEBSITES:")
    websites_to_test = [
        "https://wikipedia.org",
        "https://www.starstylezbeautystudio.com", 
        "https://amazon.com"
    ]
    
    # Test only specific components (to save time in demo)
    result = tester.test_custom_websites(
        urls=websites_to_test,
        test_types=['selenium', 'api']  # Only run these tests
    )
    
    print("\n" + "="*60)
    print("✅ DYNAMIC TESTING COMPLETE!")
    print(f"📊 Tested {len(websites_to_test)} websites")
    print("📧 Email reports sent with results")
    print("📈 All tests customized to your URLs")
    
    return result

if __name__ == "__main__":
    main()
