using NUnit.Framework;
using OpenQA.Selenium;
using OpenQA.Selenium.Chrome;
using System;
using System.Linq;

namespace SeleniumSampleTest
{
    public class AutoSeleniumTester
    {
        private IWebDriver driver;
        private string testUrl = "https://the-internet.herokuapp.com/"; // Change this to any URL you want to test

        [SetUp]
        public void Setup()
        {
            driver = new ChromeDriver();
        }

        [Test]
        public void AutoTestCommonElements()
        {
            driver.Navigate().GoToUrl(testUrl);
            Console.WriteLine($"Testing URL: {testUrl}");

            // Test all buttons
            var buttons = driver.FindElements(By.TagName("button"));
            foreach (var button in buttons)
            {
                try
                {
                    Console.WriteLine($"Clicking button: {button.Text}");
                    button.Click();
                    driver.Navigate().Back();
                }
                catch (Exception ex)
                {
                    Console.WriteLine($"Button click failed: {ex.Message}");
                }
            }

            // Test all links
            var links = driver.FindElements(By.TagName("a")).Where(a => a.Displayed && !string.IsNullOrEmpty(a.GetAttribute("href")));
            foreach (var link in links)
            {
                try
                {
                    string href = link.GetAttribute("href");
                    Console.WriteLine($"Checking link: {href}");
                    driver.Navigate().GoToUrl(href);
                    driver.Navigate().Back();
                }
                catch (Exception ex)
                {
                    Console.WriteLine($"Link navigation failed: {ex.Message}");
                }
            }

            // Test all forms
            var forms = driver.FindElements(By.TagName("form"));
            foreach (var form in forms)
            {
                try
                {
                    Console.WriteLine("Submitting form");
                    form.Submit();
                    driver.Navigate().Back();
                }
                catch (Exception ex)
                {
                    Console.WriteLine($"Form submit failed: {ex.Message}");
                }
            }
        }

        [TearDown]
        public void Teardown()
        {
            driver.Quit();
        }
    }
}
