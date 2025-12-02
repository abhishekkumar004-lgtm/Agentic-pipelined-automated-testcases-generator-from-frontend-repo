/**
 * PaymentLinks - E2E Tests
 * Generated using: Agent Pipeline + Hybrid DB
 *
 * User Flow:
 * Click Create Link button and fill amount with 100
 *
 * Pipeline:
 * - Hybrid DB Query: ✅
 * - Agent Pipeline: ✅
 * - Fields Found: 154
 * - Steps: 3
 */

import { test, expect, Page } from '@playwright/test';

test.describe('PaymentLinks Module - Complete Flow', () => {
  let page: Page;

  test.beforeEach(async ({ browser }) => {
    page = await browser.newPage();
    await page.goto('/');
    await page.waitForLoadState('networkidle');
  });

  test.afterEach(async () => {
    await page.close();
  });

  test('Complete Payment Link Creation Flow', async () => {
    // Step 1: Click on the Create Link button to open the payment link creation form
    const createLinkButton = page.locator('button:has-text("Create Link"), button:has-text("Create Payment Link")').first();
    await expect(createLinkButton).toBeVisible({ timeout: 10000 });
    await createLinkButton.click();

    // Validation: Payment link creation form or modal should be displayed
    await page.waitForSelector('[role="dialog"], form, .modal', { timeout: 10000 });
    const formOrModal = page.locator('[role="dialog"], form, .modal').first();
    await expect(formOrModal).toBeVisible();

    // Wait for form to be fully loaded
    await page.waitForTimeout(1000);

    // Step 2: Enter the amount value of 100 in the amount field
    const amountField = page.locator('input[name="amount"]');
    await expect(amountField).toBeVisible({ timeout: 5000 });
    await amountField.clear();
    await amountField.fill('100');

    // Validation: Amount field should display the value 100
    await expect(amountField).toHaveValue('100');

    // Step 3: Verify that the amount field contains the correct value
    const amountValue = await amountField.inputValue();
    expect(amountValue).toBe('100');
    await expect(amountField).toHaveValue('100');
  });

  test('Payment Link Creation with Additional Fields', async () => {
    // Navigate to create payment link
    const createLinkButton = page.locator('button:has-text("Create Link"), button:has-text("Create Payment Link")').first();
    await createLinkButton.click();
    await page.waitForSelector('[role="dialog"], form, .modal', { timeout: 10000 });

    // Fill amount field
    const amountField = page.locator('input[name="amount"]');
    await amountField.fill('100');
    await expect(amountField).toHaveValue('100');

    // Fill payment method type if available
    const paymentMethodTypeField = page.locator('input[name="paymentMethodType"]');
    if (await paymentMethodTypeField.isVisible({ timeout: 2000 }).catch(() => false)) {
      await paymentMethodTypeField.fill('card');
    }

    // Fill return URL if available
    const returnUrlField = page.locator('input[name="return_url"]');
    if (await returnUrlField.isVisible({ timeout: 2000 }).catch(() => false)) {
      await returnUrlField.fill('https://example.com/return');
    }

    // Verify all filled values
    await expect(amountField).toHaveValue('100');
  });

  test('Payment Link Creation with Payment Method Selection', async () => {
    // Open payment link creation form
    const createLinkButton = page.locator('button:has-text("Create Link"), button:has-text("Create Payment Link")').first();
    await createLinkButton.click();
    await page.waitForSelector('[role="dialog"], form, .modal', { timeout: 10000 });

    // Fill amount
    const amountField = page.locator('input[name="amount"]');
    await amountField.fill('100');

    // Select payment method if dropdown is available
    const paymentMethodSelect = page.locator('select[name="paymentMethod"], input[name="paymentMethod"]');
    if (await paymentMethodSelect.isVisible({ timeout: 2000 }).catch(() => false)) {
      const tagName = await paymentMethodSelect.evaluate(el => el.tagName.toLowerCase());
      if (tagName === 'select') {
        await paymentMethodSelect.selectOption({ index: 1 });
      }
    }

    // Check cards checkbox if available
    const cardsCheckbox = page.locator('input[type="checkbox"][name="cardsCheckBox"]');
    if (await cardsCheckbox.isVisible({ timeout: 2000 }).catch(() => false)) {
      await cardsCheckbox.check();
      await expect(cardsCheckbox).toBeChecked();
    }

    // Check UPI checkbox if available
    const upiCheckbox = page.locator('input[type="checkbox"][name="upiCheckBox"]');
    if (await upiCheckbox.isVisible({ timeout: 2000 }).catch(() => false)) {
      await upiCheckbox.check();
      await expect(upiCheckbox).toBeChecked();
    }

    // Check wallet checkbox if available
    const walletCheckbox = page.locator('input[type="checkbox"][name="walletCheckBox"]');
    if (await walletCheckbox.isVisible({ timeout: 2000 }).catch(() => false)) {
      await walletCheckbox.check();
      await expect(walletCheckbox).toBeChecked();
    }

    // Verify amount is still correct
    await expect(amountField).toHaveValue('100');
  });

  test('Payment Link Creation with Custom Fields', async () => {
    // Open payment link creation
    const createLinkButton = page.locator('button:has-text("Create Link"), button:has-text("Create Payment Link")').first();
    await createLinkButton.click();
    await page.waitForSelector('[role="dialog"], form, .modal', { timeout: 10000 });

    // Fill required amount field
    const amountField = page.locator('input[name="amount"]');
    await amountField.fill('100');

    // Fill UDF fields if available
    const udf1Field = page.locator('input[name="udf1"]');
    if (await udf1Field.isVisible({ timeout: 2000 }).catch(() => false)) {
      await udf1Field.fill('Custom Data 1');
    }

    const udf2Field = page.locator('input[name="udf2"]');
    if (await udf2Field.isVisible({ timeout: 2000 }).catch(() => false)) {
      await udf2Field.fill('Custom Data 2');
    }

    const udf3Field = page.locator('input[name="udf3"]');
    if (await udf3Field.isVisible({ timeout: 2000 }).catch(() => false)) {
      await udf3Field.fill('Custom Data 3');
    }

    const udf4Field = page.locator('input[name="udf4"]');
    if (await udf4Field.isVisible({ timeout: 2000 }).catch(() => false)) {
      await udf4Field.fill('Custom Data 4');
    }

    const udf5Field = page.locator('input[name="udf5"]');
    if (await udf5Field.isVisible({ timeout: 2000 }).catch(() => false)) {
      await udf5Field.fill('Custom Data 5');
    }

    // Fill transaction ID if available
    const txnIdField = page.locator('input[name="txnId"]');
    if (await txnIdField.isVisible({ timeout: 2000 }).catch(() => false)) {
      await txnIdField.fill('TXN123456789');
    }

    // Fill order type if available
    const orderTypeField = page.locator('input[name="orderType"]');
    if (await orderTypeField.isVisible({ timeout: 2000 }).catch(() => false)) {
      await orderTypeField.fill('online');
    }

    // Verify amount field
    await expect(amountField).toHaveValue('100');
  });

  test('Payment Link Creation with Card Details', async () => {
    // Open payment link creation
    const createLinkButton = page.locator('button:has-text("Create Link"), button:has-text("Create Payment Link")').first();
    await createLinkButton.click();
    await page.waitForSelector('[role="dialog"], form, .modal', { timeout: 10000 });

    // Fill amount
    const amountField = page.locator('input[name="amount"]');
    await amountField.fill('100');

    // Fill name on card if available
    const nameOnCardField = page.locator('input[name="nameOnCard"]');
    if (await nameOnCardField.isVisible({ timeout: 2000 }).catch(() => false)) {
      await nameOnCardField.fill('John Doe');
    }

    // Fill card last four digits if available
    const cardLastFourField = page.locator('input[name="cardLastFourDigits"]');
    if (await cardLastFourField.isVisible({ timeout: 2000 }).catch(() => false)) {
      await cardLastFourField.fill('1234');
    }

    // Fill card ISIN if available
    const cardIsinField = page.locator('input[name="cardIsin"]');
    if (await cardIsinField.isVisible({ timeout: 2000 }).catch(() => false)) {
      await cardIsinField.fill('123456');
    }

    // Fill gateway identifier if available
    const gatewayField = page.locator('input[name="gatewayIdentifier"]');
    if (await gatewayField.isVisible({ timeout: 2000 }).catch(() => false)) {
      await gatewayField.fill('stripe');
    }

    // Verify amount
    await expect(amountField).toHaveValue('100');
  });

  test('Payment Link Creation with Notification Settings', async () => {
    // Open payment link creation
    const createLinkButton = page.locator('button:has-text("Create Link"), button:has-text("Create Payment Link")').first();
    await createLinkButton.click();
    await page.waitForSelector('[role="dialog"], form, .modal', { timeout: 10000 });

    // Fill amount
    const amountField = page.locator('input[name="amount"]');
    await amountField.fill('100');

    // Check notify channels if available
    const notifyChannelsCheckbox = page.locator('input[type="checkbox"][name="notifyChannels"]');
    if (await notifyChannelsCheckbox.isVisible({ timeout: 2000 }).catch(() => false)) {
      await notifyChannelsCheckbox.check();
      await expect(notifyChannelsCheckbox).toBeChecked();
    }

    // Verify amount
    await expect(amountField).toHaveValue('100');
  });

  test('Verify Payment Link Form Validation - Empty Amount', async () => {
    // Open payment link creation
    const createLinkButton = page.locator('button:has-text("Create Link"), button:has-text("Create Payment Link")').first();
    await createLinkButton.click();
    await page.waitForSelector('[role="dialog"], form, .modal', { timeout: 10000 });

    // Try to submit without filling amount
    const submitButton = page.locator('button[type="submit"], button:has-text("Create"), button:has-text("Submit")').first();
    if (await submitButton.isVisible({ timeout: 2000 }).catch(() => false)) {
      await submitButton.click();
      
      // Wait for validation error
      await page.waitForTimeout(1000);
      
      // Check if form is still visible (validation failed)
      const formStillVisible = await page.locator('[role="dialog"], form, .modal').isVisible();
      expect(formStillVisible).toBe(true);
    }
  });

  test('Verify Payment Link Amount Field Accepts Only Numbers', async () => {
    // Open payment link creation
    const createLinkButton = page.locator('button:has-text("Create Link"), button:has-text("Create Payment Link")').first();
    await createLinkButton.click();
    await page.waitForSelector('[role="dialog"], form, .modal', { timeout: 10000 });

    // Try to fill amount with text
    const amountField = page.locator('input[name="amount"]');
    await amountField.fill('abc');
    
    // Verify the field either rejects the input or clears it
    const amountValue = await amountField.inputValue();
    expect(amountValue).not.toBe('abc');
  });

  test('Verify Payment Link Amount Field Accepts Decimal Values', async () => {
    // Open payment link creation
    const createLinkButton = page.locator('button:has-text("Create Link"), button:has-text("Create Payment Link")').first();
    await createLinkButton.click();
    await page.waitForSelector('[role="dialog"], form, .modal', { timeout: 10000 });

    // Fill amount with decimal value
    const amountField = page.locator('input[name="amount"]');
    await amountField.fill('100.50');
    
    // Verify the decimal value is accepted
    const amountValue = await amountField.inputValue();
    expect(parseFloat(amountValue)).toBeGreaterThan(0);
  });

  test('Payment Link Creation with All Available UDF Fields', async () => {
    // Open payment link creation
    const createLinkButton = page.locator('button:has-text("Create Link"), button:has-text("Create Payment Link")').first();
    await createLinkButton.click();
    await page.waitForSelector('[role="dialog"], form, .modal', { timeout: 10000 });

    // Fill amount
    const amountField = page.locator('input[name="amount"]');
    await amountField.fill('100');

    // Fill all UDF fields (1-9)
    const udfFields = [
      { name: 'udf1', value: 'UDF1 Data' },
      { name: 'udf2', value: 'UDF2 Data' },
      { name: 'udf3', value: 'UDF3 Data' },
      { name: 'udf4', value: 'UDF4 Data' },
      { name: 'udf5', value: 'UDF5 Data' },
      { name: 'udf6', value: 'UDF6 Data' },
      { name: 'udf7', value: 'UDF7 Data' },
      { name: 'udf8', value: 'UDF8 Data' },
      { name: 'udf9', value: 'UDF9 Data' }
    ];

    for (const udf of udfFields) {
      const udfField = page.locator(`input[name="${udf.name}"]`);
      if (await udfField.isVisible({ timeout: 2000 }).catch(() => false)) {
        await udfField.fill(udf.value);
        await expect(udfField).toHaveValue(udf.value);
      }
    }

    // Verify amount is still correct
    await expect(amountField).toHaveValue('100');
  });

  test('Payment Link Creation with Return URL', async () => {
    // Open payment link creation
    const createLinkButton = page.locator('button:has-text("Create Link"), button:has-text("Create Payment Link")').first();
    await createLinkButton.click();
    await page.waitForSelector('[role="dialog"], form, .modal', { timeout: 10000 });

    // Fill amount
    const amountField = page.locator('input[name="amount"]');
    await amountField.fill('100');

    // Fill return URL
    const returnUrlField = page.locator('input[name="return_url"]');
    if (await returnUrlField.isVisible({ timeout: 2000 }).catch(() => false)) {
      await returnUrlField.fill('https://example.com/payment/success');
      await expect(returnUrlField).toHaveValue('https://example.com/payment/success');
    }

    // Verify amount
    await expect(amountField).toHaveValue('100');
  });

  test('Payment Link Creation with Multiple Payment Methods', async () => {
    // Open payment link creation
    const createLinkButton = page.locator('button:has-text("Create Link"), button:has-text("Create Payment Link")').first();
    await createLinkButton.click();
    await page.waitForSelector('[role="dialog"], form, .modal', { timeout: 10000 });

    // Fill amount
    const amountField = page.locator('input[name="amount"]');
    await amountField.fill('100');

    // Enable multiple payment methods
    const paymentMethodCheckboxes = [
      { name: 'cardsCheckBox', label: 'Cards' },
      { name: 'upiCheckBox', label: 'UPI' },
      { name: 'walletCheckBox', label: 'Wallet' },
      { name: 'payLaterCheckBox', label: 'Pay Later' }
    ];

    for (const checkbox of paymentMethodCheckboxes) {
      const checkboxElement = page.locator(`input[type="checkbox"][name="${checkbox.name}"]`);
      if (await checkboxElement.isVisible({ timeout: 2000 }).catch(() => false)) {
        await checkboxElement.check();
        await expect(checkboxElement).toBeChecked();
      }
    }

    // Verify amount
    await expect(amountField).toHaveValue('100');
  });

  test('Verify Payment Link Form Modal Close', async () => {
    // Open payment link creation
    const createLinkButton = page.locator('button:has-text("Create Link"), button:has-text("Create Payment Link")').first();
    await createLinkButton.click();
    await page.waitForSelector('[role="dialog"], form, .modal', { timeout: 10000 });

    // Fill amount
    const amountField = page.locator('input[name="amount"]');
    await amountField.fill('100');
    await expect(amountField).toHaveValue('100');

    // Close modal
    const closeButton = page.locator('button[aria-label="Close"], button:has-text("Cancel"), [role="dialog"] button.close').first();
    if (await closeButton.isVisible({ timeout: 2000 }).catch(() => false)) {
      await closeButton.click();
      
      // Verify modal is closed
      await page.waitForTimeout(1000);
      const modalVisible = await page.locator('[role="dialog"]').isVisible().catch(() => false);
      expect(modalVisible).toBe(false);
    }
  });

  test('Payment Link Creation with Payment Method Type Field', async () => {
    // Open payment link creation
    const createLinkButton = page.locator('button:has-text("Create Link"), button:has-text("Create Payment Link")').first();
    await createLinkButton.click();
    await page.waitForSelector('[role="dialog"], form, .modal', { timeout: 10000 });

    // Fill amount
    const amountField = page.locator('input[name="amount"]');
    await amountField.fill('100');

    // Fill payment method type
    const paymentMethodTypeField = page.locator('input[name="paymentMethodType"]');
    if (await paymentMethodTypeField.isVisible({ timeout: 2000 }).catch(() => false)) {
      await paymentMethodTypeField.fill('card');
      await expect(paymentMethodTypeField).toHaveValue('card');
    }

    // Verify amount
    await expect(amountField).toHaveValue('100');
  });

  test('Verify Payment Link Amount Field Updates Correctly', async () => {
    // Open payment link creation
    const createLinkButton = page.locator('button:has-text("Create Link"), button:has-text("Create Payment Link")').first();
    await createLinkButton.click();
    await page.waitForSelector('[role="dialog"], form, .modal', { timeout: 10000 });

    // Fill amount with initial value
    const amountField = page.locator('input[name="amount"]');
    await amountField.fill('100');
    await expect(amountField).toHaveValue('100');

    // Update amount to new value
    await amountField.clear();
    await amountField.fill('200');
    await expect(amountField).toHaveValue('200');

    // Update amount to another value
    await amountField.clear();
    await amountField.fill('150');
    await expect(amountField).toHaveValue('150');
  });
});
