# Simple test to verify config file creation
import os
import configparser

config_file = os.path.join(os.path.expanduser("~"), ".nature_qa_config.ini")
print(f"Config file path: {config_file}")

# Test creating config file
config = configparser.ConfigParser()
config.add_section('EMAIL')
config.set('EMAIL', 'smtp_server', 'smtp.gmail.com')
config.set('EMAIL', 'smtp_port', '587')
config.set('EMAIL', 'test', 'value')

try:
    with open(config_file, 'w') as f:
        config.write(f)
    print("✅ Config file created successfully!")
    
    # Test reading it back
    test_config = configparser.ConfigParser()
    test_config.read(config_file)
    print(f"✅ Config file readable: {list(test_config.sections())}")
    
    if os.path.exists(config_file):
        print(f"✅ File exists and size: {os.path.getsize(config_file)} bytes")
    
except Exception as e:
    print(f"❌ Error: {e}")
