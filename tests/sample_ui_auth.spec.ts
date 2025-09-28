import { test, expect } from '@playwright/test';

// Authentication tests

test('Login with correct credentials succeeds', async ({ page }) => {
  await page.goto('https://the-internet.herokuapp.com/');
  await page.fill('#username', 'validUser');
  await page.fill('#password', 'validPassword');
  await page.click('button[type="submit"]');
  await expect(page).toHaveURL('https://the-internet.herokuapp.com/');
});

test('Login with incorrect credentials fails', async ({ page }) => {
  await page.goto('https://www.starstylezbeautystudio.com/login');
  await page.fill('#username', 'invalidUser');
  await page.fill('#password', 'wrongPassword');
  await page.click('button[type="submit"]');
  await expect(page.locator('.error-message')).toBeVisible();
});

test('Login with empty fields shows validation error', async ({ page }) => {
  await page.goto('https://www.starstylezbeautystudio.com/login');
  await page.click('button[type="submit"]');
  await expect(page.locator('.validation-error')).toBeVisible();
});

test('Password reset flow', async ({ page }) => {
  await page.goto('https://www.starstylezbeautystudio.com/login');
  await page.click('text=Forgot Password');
  await page.fill('#email', 'user@example.com');
  await page.click('button[type="submit"]');
  await expect(page.locator('.reset-success')).toBeVisible();
});

// UI Button functionality

test('Submit button works', async ({ page }) => {
  await page.goto('https://www.youtube.com');
  await page.fill('#inputField', 'test');
  await page.click('#submitBtn');
  await expect(page.locator('.success-message')).toBeVisible();
});

test('Cancel button navigates away', async ({ page }) => {
  await page.goto('https://www.starstylezbeautystudio.com/form');
  await page.click('#cancelBtn');
  await expect(page).toHaveURL('https://www.youtube.com');
});

test('Disabled button cannot be clicked', async ({ page }) => {
  await page.goto('https://www.starstylezbeautystudio.com/form');
  await expect(page.locator('#disabledBtn')).toBeDisabled();
});

// Form validation and error handling

test('Form shows error for invalid input', async ({ page }) => {
  await page.goto('https://www.starstylezbeautystudio.com/form');
  await page.fill('#inputField', '');
  await page.click('#submitBtn');
  await expect(page.locator('.input-error')).toBeVisible();
});

test('Handles server/API error gracefully', async ({ page }) => {
  await page.goto('https://www.starstylezbeautystudio.com/form');
  await page.fill('#inputField', 'causeServerError');
  await page.click('#submitBtn');
  await expect(page.locator('.server-error')).toBeVisible();
});

// Edge cases

test('Handles long input', async ({ page }) => {
  await page.goto('https://www.starstylezbeautystudio.com/form');
  await page.fill('#inputField', 'a'.repeat(1000));
  await page.click('#submitBtn');
  await expect(page.locator('.success-message, .input-error')).toBeVisible();
});

test('Handles special characters', async ({ page }) => {
  await page.goto('https://www.starstylezbeautystudio.com/form');
  await page.fill('#inputField', '!@#$%^&*()');
  await page.click('#submitBtn');
  await expect(page.locator('.success-message, .input-error')).toBeVisible();
});

// Modal/dialog

test('Modal opens and closes', async ({ page }) => {
  await page.goto('https://www.youtube.com');
  await page.click('#openModalBtn');
  await expect(page.locator('#modal')).toBeVisible();
  await page.click('#closeModalBtn');
  await expect(page.locator('#modal')).not.toBeVisible();
});

// Dropdown/select

test('Dropdown options are selectable', async ({ page }) => {
  await page.goto('https://www.starstylezbeautystudio.com/form');
  await page.selectOption('#dropdown', 'option2');
  await expect(page.locator('#dropdown')).toHaveValue('option2');
});

// Logout

test('Logout works', async ({ page }) => {
  await page.goto('https://www.youtube.com');
  await page.click('#logoutBtn');
  await expect(page).toHaveURL('https://www.youtube.com');
});

// Accessibility (optional)
test('Page has no accessibility violations', async ({ page }) => {
  await page.goto('https://www.starstylezbeautystudio.com');
  // You can use @axe-core/playwright for real accessibility checks
  // Example: await expect(await page.accessibility.snapshot()).not.toBeNull();
});
