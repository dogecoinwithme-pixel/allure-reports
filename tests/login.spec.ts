import { test, expect } from '@playwright/test';

test.describe('QA Framework E2E Tests', () => {
  test('should load the QA Testing Server homepage', async ({ page }) => {
    // Navigate to the local server
    await page.goto('/');
    
    // Verify page title
    await expect(page).toHaveTitle(/QA Testing Server/);
    
    // Check for key elements
    await expect(page.locator('h1')).toContainText('QA Testing Server');
    await expect(page.locator('.status')).toContainText('Server Status: Active');
    
    // Verify testing tools section
    await expect(page.locator('.tool').first()).toContainText('Testing Tools');
    
    // Check for directory structure section  
    await expect(page.locator('.tool').nth(1)).toContainText('Directory Structure');
    
    // Verify configuration section
    await expect(page.locator('.tool').nth(2)).toContainText('Configuration');
    
    console.log('✅ Homepage loaded successfully');
  });

  test('should navigate to test directories', async ({ page }) => {
    await page.goto('/');
    
    // Click on tests directory link
    await page.click('a[href="/tests/"]');
    
    // Verify we're in the tests directory
    await expect(page.locator('body')).toContainText('test_');
    
    console.log('✅ Tests directory navigation works');
  });

  test('should verify server is responsive', async ({ page }) => {
    const startTime = Date.now();
    
    await page.goto('/');
    
    const loadTime = Date.now() - startTime;
    
    // Server should respond within 2 seconds
    expect(loadTime).toBeLessThan(2000);
    
    console.log(`✅ Server response time: ${loadTime}ms`);
  });

  test('should test different viewport sizes', async ({ page }) => {
    // Test desktop
    await page.setViewportSize({ width: 1920, height: 1080 });
    await page.goto('/');
    await expect(page.locator('h1')).toBeVisible();
    
    // Test tablet
    await page.setViewportSize({ width: 768, height: 1024 });
    await page.goto('/');
    await expect(page.locator('h1')).toBeVisible();
    
    // Test mobile
    await page.setViewportSize({ width: 375, height: 667 });
    await page.goto('/');
    await expect(page.locator('h1')).toBeVisible();
    
    console.log('✅ Responsive design works across viewports');
  });

  test('should verify all essential elements are present', async ({ page }) => {
    await page.goto('/');
    
    // Check all major sections exist
    const elements = [
      'h1:has-text("QA Testing Server")',
      '.status:has-text("Server Status: Active")',
      '.tools',
      '.file-list',
      '.timestamp'
    ];
    
    for (const element of elements) {
      await expect(page.locator(element)).toBeVisible();
    }
    
    console.log('✅ All essential elements are present');
  });
});