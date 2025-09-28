import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class TestWebAutomation:
    
    def setup_method(self):
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        self.driver = webdriver.Chrome(options=chrome_options)
        self.wait = WebDriverWait(self.driver, 10)
        
    def teardown_method(self):
        if self.driver:
            self.driver.quit()
    
    def test_youtube_page_load(self):
        """Test YouTube page loads successfully"""
        self.driver.get("https://www.youtube.com")
        assert "YouTube" in self.driver.title
        
    def test_youtube_search_functionality(self):
        """Test YouTube search works correctly"""
        self.driver.get("https://www.youtube.com")
        search_box = self.wait.until(EC.presence_of_element_located((By.NAME, "search_query")))
        search_box.send_keys("automation testing")
        search_box.submit()
        
        # Wait for results
        self.wait.until(EC.url_contains("search"))
        assert "search" in self.driver.current_url
        
    def test_https_security(self):
        """Test HTTPS security is enforced"""
        self.driver.get("https://www.youtube.com")
        assert self.driver.current_url.startswith("https://")
        
    def test_intentional_failure_demo(self):
        """This test will fail to demonstrate failure analysis"""
        self.driver.get("https://www.youtube.com")
        # This will fail - element doesn't exist
        nonexistent = self.driver.find_element(By.ID, "this-element-does-not-exist")
        assert nonexistent.is_displayed()
        
    def test_timeout_failure_demo(self):
        """This test will fail due to timeout"""
        self.driver.get("https://www.youtube.com")
        # This will timeout
        self.wait.until(EC.presence_of_element_located((By.ID, "nonexistent-element-timeout-test")))
