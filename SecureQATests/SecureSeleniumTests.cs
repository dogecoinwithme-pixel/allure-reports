using NUnit.Framework;
using OpenQA.Selenium;
using OpenQA.Selenium.Chrome;
using WebDriverManager;
using WebDriverManager.DriverConfigs.Impl;
using Allure.NUnit;
using Allure.NUnit.Attributes;

namespace SecureQATests
{
    [TestFixture]
    [AllureNUnit]
    public class SecureSeleniumTests
    {
        private IWebDriver? driver;

        [OneTimeSetUp]
        public void OneTimeSetup()
        {
            try
            {
                // Auto-manage ChromeDriver to match installed Chrome version
                new DriverManager().SetUpDriver(new ChromeConfig());
                TestContext.WriteLine("ChromeDriver setup completed successfully");
            }
            catch (Exception ex)
            {
                TestContext.WriteLine($"Failed to setup ChromeDriver: {ex.Message}");
                throw;
            }
        }

        [SetUp]
        [AllureStep("Initialize browser")]
        public void Setup()
        {
            try
            {
                var options = new ChromeOptions();
                options.AddArguments("--start-maximized", "--disable-web-security", "--disable-features=VizDisplayCompositor");
                
                driver = new ChromeDriver(options);
                driver.Manage().Timeouts().ImplicitWait = TimeSpan.FromSeconds(10);
                TestContext.WriteLine("Browser initialized successfully");
            }
            catch (Exception ex)
            {
                TestContext.WriteLine($"Failed to initialize browser: {ex.Message}");
                Assert.Fail($"Browser initialization failed: {ex.Message}");
            }
        }

        [Test]
        [AllureFeature("Web Navigation")]
        [AllureStory("Homepage Loading")]
        [AllureSeverity(SeverityLevel.critical)]
        public void YouTubeHomePageLoads()
        {
            try
            {
                driver?.Navigate().GoToUrl("https://www.youtube.com");
                
                // Wait for page to load and verify title
                var wait = new OpenQA.Selenium.Support.UI.WebDriverWait(driver, TimeSpan.FromSeconds(10));
                wait.Until(d => d.Title.Contains("YouTube"));
                
                Assert.That(driver.Title, Does.Contain("YouTube"), "YouTube homepage should load with correct title");
                TestContext.WriteLine($"✓ Page loaded successfully. Title: {driver.Title}");
            }
            catch (Exception ex)
            {
                TestContext.WriteLine($"✗ Test failed: {ex.Message}");
                TakeScreenshot("YouTubeHomePageLoads_Failed");
                throw;
            }
        }

        [Test]
        [AllureFeature("Web Navigation")]
        [AllureStory("Search Functionality")]
        [AllureSeverity(SeverityLevel.normal)]
        public void YouTubeSearchFunctionality()
        {
            try
            {
                driver?.Navigate().GoToUrl("https://www.youtube.com");
                
                // Find search box and perform search
                var searchBox = driver?.FindElement(By.Name("search_query"));
                searchBox?.Clear();
                searchBox?.SendKeys("selenium automation");
                searchBox?.SendKeys(Keys.Enter);
                
                // Wait for results page
                var wait = new OpenQA.Selenium.Support.UI.WebDriverWait(driver, TimeSpan.FromSeconds(10));
                wait.Until(d => d.Url.Contains("results"));
                
                Assert.That(driver.Url, Does.Contain("results"), "Search should redirect to results page");
                TestContext.WriteLine("✓ Search functionality working correctly");
            }
            catch (Exception ex)
            {
                TestContext.WriteLine($"✗ Test failed: {ex.Message}");
                TakeScreenshot("YouTubeSearchFunctionality_Failed");
                throw;
            }
        }

        [Test]
        [AllureFeature("Security")]
        [AllureStory("HTTPS Verification")]
        [AllureSeverity(SeverityLevel.critical)]
        public void VerifyHTTPSConnection()
        {
            try
            {
                driver?.Navigate().GoToUrl("https://www.youtube.com");
                
                var currentUrl = driver?.Url;
                Assert.That(currentUrl, Does.StartWith("https://"), "Site should use HTTPS");
                TestContext.WriteLine($"✓ HTTPS verification passed. URL: {currentUrl}");
            }
            catch (Exception ex)
            {
                TestContext.WriteLine($"✗ Security test failed: {ex.Message}");
                TakeScreenshot("VerifyHTTPSConnection_Failed");
                throw;
            }
        }

        private void TakeScreenshot(string testName)
        {
            try
            {
                if (driver is ITakesScreenshot screenshotDriver)
                {
                    var screenshot = screenshotDriver.GetScreenshot();
                    var fileName = $"{testName}_{DateTime.Now:yyyyMMdd_HHmmss}.png";
                    var filePath = Path.Combine(TestContext.CurrentContext.WorkDirectory, "Screenshots", fileName);
                    
                    Directory.CreateDirectory(Path.GetDirectoryName(filePath)!);
                    screenshot.SaveAsFile(filePath);
                    
                    // Attach to Allure report
                    AllureApi.AddAttachment("Screenshot", "image/png", filePath);
                    TestContext.WriteLine($"Screenshot saved: {filePath}");
                }
            }
            catch (Exception ex)
            {
                TestContext.WriteLine($"Failed to take screenshot: {ex.Message}");
            }
        }

        [TearDown]
        [AllureStep("Cleanup browser")]
        public void Teardown()
        {
            try
            {
                driver?.Quit();
                driver?.Dispose();
                TestContext.WriteLine("Browser cleanup completed");
            }
            catch (Exception ex)
            {
                TestContext.WriteLine($"Error during cleanup: {ex.Message}");
            }
        }
    }
}
