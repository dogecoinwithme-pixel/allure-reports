using OpenQA.Selenium;
using OpenQA.Selenium.Chrome;
using OpenQA.Selenium.Support.UI;
using NUnit.Framework;
using System;
using System.Collections.Generic;
using System.Net.Http;
using System.Threading;
using System.Linq;
using System.Net;

namespace ProfessionalQATests
{
    [TestFixture]
    public class ComprehensiveSecurityTests
    {
        private IWebDriver driver;
        private WebDriverWait wait;
        private List<string> performanceMetrics = new List<string>();

        [SetUp]
        public void Setup()
        {
            var options = new ChromeOptions();
            options.AddArgument("--headless");
            options.AddArgument("--no-sandbox");
            options.AddArgument("--disable-dev-shm-usage");
            options.AddArgument("--disable-gpu");
            options.AddArgument("--window-size=1920,1080");
            options.AddArgument("--disable-blink-features=AutomationControlled");
            options.AddUserProfilePreference("profile.default_content_setting_values.notifications", 2);
            
            driver = new ChromeDriver(options);
            wait = new WebDriverWait(driver, TimeSpan.FromSeconds(30));
            
            TestContext.WriteLine("Enterprise Test Environment Initialized");
        }

    [Test]
    public void Test_YouTube_PageLoad_Security()
    {
        try
        {
            driver.Navigate().GoToUrl("https://www.youtube.com");
            
            // Verify page loads
            Assert.That(driver.Title.Contains("YouTube"), Is.True, 
                "YouTube page should load and contain 'YouTube' in title");
            
            // Verify HTTPS security
            string currentUrl = driver.Url;
            Assert.That(currentUrl.StartsWith("https://"), Is.True, 
                "Site should use HTTPS for security");
            
            Console.WriteLine($"✅ Page loaded securely. Title: {driver.Title}");
            Console.WriteLine($"🔒 Security verified. HTTPS URL: {currentUrl}");
        }
        catch (Exception ex)
        {
            Console.WriteLine($"❌ Test failed: {ex.Message}");
            throw;
        }
    }

    [Test]
    public void Test_YouTube_Search_Functionality()
    {
        try
        {
            driver.Navigate().GoToUrl("https://www.youtube.com");
            
            var searchBox = driver.FindElement(By.Name("search_query"));
            searchBox.SendKeys("Professional QA Testing");
            searchBox.SendKeys(Keys.Return);
            
            var wait = new WebDriverWait(driver, TimeSpan.FromSeconds(10));
            wait.Until(d => d.FindElements(By.CssSelector("#video-title")).Count > 0);
            
            var searchResults = driver.FindElements(By.CssSelector("#video-title"));
            Assert.That(searchResults.Count, Is.GreaterThan(0), 
                "Search should return video results");
            
            Console.WriteLine($"🔍 Search completed successfully. Found {searchResults.Count} results");
        }
        catch (Exception ex)
        {
            Console.WriteLine($"❌ Search test failed: {ex.Message}");
            throw;
        }
    }

    [Test]
    public void Test_Security_HTTPS_Validation()
    {
        try
        {
            driver.Navigate().GoToUrl("https://www.google.com");
            
            string currentUrl = driver.Url;
            Assert.That(currentUrl.StartsWith("https://"), Is.True, 
                "Google should use HTTPS for security");
            
            // Verify page title loads correctly
            Assert.That(driver.Title, Is.Not.Empty, 
                "Page title should not be empty");
            
            Console.WriteLine($"🔐 Security test passed. HTTPS verified for: {currentUrl}");
        }
        catch (Exception ex)
        {
            Console.WriteLine($"❌ Security test failed: {ex.Message}");
            throw;
        }
    }

    [TearDown]
    public void TearDown()
    {
        driver?.Quit();
        driver?.Dispose();
    }
}
