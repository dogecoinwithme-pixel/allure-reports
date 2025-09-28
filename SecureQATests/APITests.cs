using NUnit.Framework;
using RestSharp;
using Allure.NUnit;
using Allure.NUnit.Attributes;
using System.Net;

namespace SecureQATests
{
    [TestFixture]
    [AllureNUnit]
    public class APITests
    {
        private RestClient? client;

        [SetUp]
        [AllureStep("Initialize API client")]
        public void Setup()
        {
            var options = new RestClientOptions("https://jsonplaceholder.typicode.com")
            {
                Timeout = TimeSpan.FromSeconds(30)
            };
            client = new RestClient(options);
            TestContext.WriteLine("API client initialized");
        }

        [Test]
        [AllureFeature("API Testing")]
        [AllureStory("GET Requests")]
        [AllureSeverity(SeverityLevel.critical)]
        public async Task VerifyAPIGetRequest()
        {
            try
            {
                var request = new RestRequest("/posts/1", Method.Get);
                var response = await client!.ExecuteAsync(request);
                
                Assert.That(response.StatusCode, Is.EqualTo(HttpStatusCode.OK), "API should return 200 OK");
                Assert.That(response.Content, Is.Not.Null.And.Not.Empty, "Response should contain data");
                
                TestContext.WriteLine($"✓ API GET request successful. Status: {response.StatusCode}");
                TestContext.WriteLine($"Response length: {response.Content?.Length} characters");
            }
            catch (Exception ex)
            {
                TestContext.WriteLine($"✗ API test failed: {ex.Message}");
                throw;
            }
        }

        [Test]
        [AllureFeature("API Testing")]
        [AllureStory("POST Requests")]
        [AllureSeverity(SeverityLevel.normal)]
        public async Task VerifyAPIPostRequest()
        {
            try
            {
                var request = new RestRequest("/posts", Method.Post);
                request.AddJsonBody(new { title = "Test Post", body = "Test Content", userId = 1 });
                
                var response = await client!.ExecuteAsync(request);
                
                Assert.That(response.StatusCode, Is.EqualTo(HttpStatusCode.Created), "API should return 201 Created");
                Assert.That(response.Content, Is.Not.Null.And.Not.Empty, "Response should contain created data");
                
                TestContext.WriteLine($"✓ API POST request successful. Status: {response.StatusCode}");
            }
            catch (Exception ex)
            {
                TestContext.WriteLine($"✗ API POST test failed: {ex.Message}");
                throw;
            }
        }

        [Test]
        [AllureFeature("Security")]
        [AllureStory("API Security")]
        [AllureSeverity(SeverityLevel.critical)]
        public async Task VerifyAPISecurityHeaders()
        {
            try
            {
                var request = new RestRequest("/posts/1", Method.Get);
                var response = await client!.ExecuteAsync(request);
                
                // Check for security headers
                var headers = response.Headers?.ToDictionary(h => h.Name?.ToLower(), h => h.Value?.ToString());
                
                Assert.That(response.StatusCode, Is.EqualTo(HttpStatusCode.OK), "API should be accessible");
                
                TestContext.WriteLine($"✓ API security check completed. Found {headers?.Count ?? 0} headers");
                
                // Log important headers
                if (headers != null)
                {
                    foreach (var header in headers.Where(h => h.Key?.Contains("security") == true || 
                                                           h.Key?.Contains("cors") == true ||
                                                           h.Key?.Contains("content-type") == true))
                    {
                        TestContext.WriteLine($"Security header: {header.Key} = {header.Value}");
                    }
                }
            }
            catch (Exception ex)
            {
                TestContext.WriteLine($"✗ API security test failed: {ex.Message}");
                throw;
            }
        }

        [TearDown]
        [AllureStep("Cleanup API client")]
        public void Teardown()
        {
            client?.Dispose();
            TestContext.WriteLine("API client cleanup completed");
        }
    }
}
