// Page objects can be added here for more advanced tests
import { test, expect } from '@playwright/test';
import { allure } from 'allure-playwright';

// Base URL to test
const BASE_URL = 'https://the-internet.herokuapp.com/';
test('Homepage loads and has correct title', async ({ page }) => {
  allure.label('feature', 'Homepage');
  await page.goto(BASE_URL);
  await expect(page).toHaveTitle(/StarStylez Beauty Studio/i);
  await page.screenshot({ path: 'reports/homepage.png' });
});

test('Home screen buttons are present', async ({ page }) => {
  allure.label('feature', 'Home Buttons');
  await page.goto(BASE_URL);
  // Check for main navigation buttons
  await expect(page.locator('a.xfxJ27.wixui-vertical-menu__item-label', { hasText: 'HOME' })).toBeVisible();
  await expect(page.locator('a', { hasText: 'ABOUT US' })).toBeVisible();
  await expect(page.locator('a', { hasText: 'PREMIUM SERVICES' })).toBeVisible();
  await expect(page.locator('a', { hasText: 'HAIR CARE' })).toBeVisible();
  await expect(page.locator('a', { hasText: 'HAIR EXTENSIONS' })).toBeVisible();
  await expect(page.locator('a', { hasText: 'BOUTIQUE' })).toBeVisible();
  await expect(page.locator('a', { hasText: 'BEAUTY BLOG' })).toBeVisible();
  await page.screenshot({ path: 'reports/home_buttons.png' });
});
