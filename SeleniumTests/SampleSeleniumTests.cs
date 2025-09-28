using NUnit.Framework;
using OpenQA.Selenium;
using OpenQA.Selenium.Chrome;

namespace SeleniumSampleTest
{
    public class SampleSeleniumTests
    {
        private IWebDriver driver;

        [SetUp]
        public void Setup()
        {
            driver = new ChromeDriver();
        }

        [Test]
        public void YouTubeHomePageLoads()
        {
            driver.Navigate().GoToUrl("https://www.youtube.com");
            Assert.IsTrue(driver.Title.Contains("YouTube"));
        }

        [TearDown]
        public void Teardown()
        {
            driver.Quit();
        }
    }
}
