import { test, expect } from '@playwright/test';

/**
 * AdminUsersList Tests
 * Generated from comprehensive vector DB
 * Total scenarios: 123
 * Total fields: 155
 * Generated: 2025-12-01T13:20:27.729641
 */

test('Successfully create user with required fields', async ({ page }) => {
  // Navigate to AdminUsersList
  await page.goto('/');
  // Click create button
  // Fill assignee_username with valid data
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email with valid data
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name with valid data
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no with valid data
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable with valid data
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables with valid data
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email with valid data
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName with valid data
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId with valid data
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name with valid data
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config with valid data
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode with valid data
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name with valid data
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct with valid data
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName with valid data
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage with valid data
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category with valid data
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name with valid data
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden with valid data
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name with valid data
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid with valid data
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank with valid data
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply with valid data
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv with valid data
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header with valid data
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name with valid data
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code with valid data
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry with valid data
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8 with valid data
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9 with valid data
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode with valid data
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name with valid data
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway with valid data
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7 with valid data
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1 with valid data
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status with valid data
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id with valid data
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address with valid data
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName with valid data
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink with valid data
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email with valid data
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body with valid data
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title with valid data
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode with valid data
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType with valid data
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails with valid data
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds with valid data
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle with valid data
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId with valid data
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6 with valid data
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName with valid data
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5 with valid data
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider with valid data
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId with valid data
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id with valid data
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText with valid data
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName with valid data
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4 with valid data
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime with valid data
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status with valid data
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name with valid data
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat with valid data
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type with valid data
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType with valid data
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry with valid data
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf with valid data
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3 with valid data
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id with valid data
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure with valid data
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name with valid data
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile with valid data
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint with valid data
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name with valid data
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps with valid data
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode with valid data
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation with valid data
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10 with valid data
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name with valid data
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment with valid data
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity with valid data
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode with valid data
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber with valid data
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId with valid data
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc with valid data
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber with valid data
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time with valid data
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode with valid data
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom with valid data
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled with valid data
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id with valid data
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes with valid data
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle with valid data
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled with valid data
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type with valid data
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access with valid data
  await page.fill('input[name="access"]', 'Test access');
  // Fill email with valid data
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId with valid data
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId with valid data
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId with valid data
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form
  await page.click('button[type='submit']');
  // Verify create user successful
  // TODO: Add assertion
});

test('Test assignee_username required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for assignee_username
  // TODO: Add assertion
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test assignee_email required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for assignee_email
  // TODO: Add assertion
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test name required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for name
  // TODO: Add assertion
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test acc_no required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for acc_no
  // TODO: Add assertion
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test editable required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for editable
  // TODO: Add assertion
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test actionables required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for actionables
  // TODO: Add assertion
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test email required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for email
  // TODO: Add assertion
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test tradeName required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for tradeName
  // TODO: Add assertion
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test associateId required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for associateId
  // TODO: Add assertion
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test full_name required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for full_name
  // TODO: Add assertion
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test config required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for config
  // TODO: Add assertion
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test countryCode required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for countryCode
  // TODO: Add assertion
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test config_name required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for config_name
  // TODO: Add assertion
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test is_mimir_rca_correct required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for is_mimir_rca_correct
  // TODO: Add assertion
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test boardName required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for boardName
  // TODO: Add assertion
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test errorMessage required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for errorMessage
  // TODO: Add assertion
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test category required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for category
  // TODO: Add assertion
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test new_scenario_name required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for new_scenario_name
  // TODO: Add assertion
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test ui_configs.is_hidden required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for ui_configs.is_hidden
  // TODO: Add assertion
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test task_name required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for task_name
  // TODO: Add assertion
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test mid required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for mid
  // TODO: Add assertion
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test bank required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for bank
  // TODO: Add assertion
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test ui_configs.auto_apply required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for ui_configs.auto_apply
  // TODO: Add assertion
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test cvv required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for cvv
  // TODO: Add assertion
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test header required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for header
  // TODO: Add assertion
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test task_name required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for task_name
  // TODO: Add assertion
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test ifsc_code required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for ifsc_code
  // TODO: Add assertion
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test cardIssuerCountry required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for cardIssuerCountry
  // TODO: Add assertion
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test udf8 required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for udf8
  // TODO: Add assertion
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test udf9 required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for udf9
  // TODO: Add assertion
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test httpCode required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for httpCode
  // TODO: Add assertion
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test holder_name required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for holder_name
  // TODO: Add assertion
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test gateway required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for gateway
  // TODO: Add assertion
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test udf7 required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for udf7
  // TODO: Add assertion
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test udf1 required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for udf1
  // TODO: Add assertion
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test ops_completion_status required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for ops_completion_status
  // TODO: Add assertion
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test org_entity_id required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for org_entity_id
  // TODO: Add assertion
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test address required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for address
  // TODO: Add assertion
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test legalName required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for legalName
  // TODO: Add assertion
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test errorInfoLink required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for errorInfoLink
  // TODO: Add assertion
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test email required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for email
  // TODO: Add assertion
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test body required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for body
  // TODO: Add assertion
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test title required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for title
  // TODO: Add assertion
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test errorCode required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for errorCode
  // TODO: Add assertion
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test extendedCardType required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for extendedCardType
  // TODO: Add assertion
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test internal_team_emails required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for internal_team_emails
  // TODO: Add assertion
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test pocIds required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for pocIds
  // TODO: Add assertion
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test mainTitle required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for mainTitle
  // TODO: Add assertion
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test merchantId required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for merchantId
  // TODO: Add assertion
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test udf6 required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for udf6
  // TODO: Add assertion
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test merchantLegalName required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for merchantLegalName
  // TODO: Add assertion
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test udf5 required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for udf5
  // TODO: Add assertion
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test lastUpdatedProvider required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for lastUpdatedProvider
  // TODO: Add assertion
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test workspaceId required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for workspaceId
  // TODO: Add assertion
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test group_id required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for group_id
  // TODO: Add assertion
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test buttonText required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for buttonText
  // TODO: Add assertion
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test merchantName required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for merchantName
  // TODO: Add assertion
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test udf4 required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for udf4
  // TODO: Add assertion
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test scriptTime required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for scriptTime
  // TODO: Add assertion
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test ops_status required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for ops_status
  // TODO: Add assertion
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test product_name required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for product_name
  // TODO: Add assertion
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test assignee_tat required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for assignee_tat
  // TODO: Add assertion
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test entity_type required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for entity_type
  // TODO: Add assertion
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test entityType required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for entityType
  // TODO: Add assertion
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test expiry required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for expiry
  // TODO: Add assertion
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test agreement_pdf required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for agreement_pdf
  // TODO: Add assertion
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test udf3 required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for udf3
  // TODO: Add assertion
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test sub_entity_id required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for sub_entity_id
  // TODO: Add assertion
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test tenure required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for tenure
  // TODO: Add assertion
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test name required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for name
  // TODO: Add assertion
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test mobile required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for mobile
  // TODO: Add assertion
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test cardFingerprint required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for cardFingerprint
  // TODO: Add assertion
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test bene_name required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for bene_name
  // TODO: Add assertion
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test tps required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for tps
  // TODO: Add assertion
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test testMode required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for testMode
  // TODO: Add assertion
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test designation required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for designation
  // TODO: Add assertion
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test udf10 required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for udf10
  // TODO: Add assertion
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test name required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for name
  // TODO: Add assertion
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test is_mimir_rca_correct_comment required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for is_mimir_rca_correct_comment
  // TODO: Add assertion
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test payment_sub_entity required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for payment_sub_entity
  // TODO: Add assertion
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test gatewayEmiCode required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for gatewayEmiCode
  // TODO: Add assertion
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test mobileNumber required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for mobileNumber
  // TODO: Add assertion
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test resellerId required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for resellerId
  // TODO: Add assertion
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test rejection_desc required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for rejection_desc
  // TODO: Add assertion
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test cardNumber required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for cardNumber
  // TODO: Add assertion
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test time required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for time
  // TODO: Add assertion
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test merchantCategoryCode required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for merchantCategoryCode
  // TODO: Add assertion
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test choose_custom required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for choose_custom
  // TODO: Add assertion
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test isScriptScheduled required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for isScriptScheduled
  // TODO: Add assertion
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test entity_id required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for entity_id
  // TODO: Add assertion
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test eligibleCountryCodes required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for eligibleCountryCodes
  // TODO: Add assertion
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test contextTitle required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for contextTitle
  // TODO: Add assertion
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test hdfcIvrEnabled required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for hdfcIvrEnabled
  // TODO: Add assertion
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test file_type required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for file_type
  // TODO: Add assertion
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test access required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for access
  // TODO: Add assertion
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test email required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for email
  // TODO: Add assertion
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test tenantId required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for tenantId
  // TODO: Add assertion
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test mandateId required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for mandateId
  // TODO: Add assertion
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test prdMerchantId required field validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Submit form with missing required field
  await page.click('button[type='submit']');
  // Verify validation error for prdMerchantId
  // TODO: Add assertion
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Verify error disappears
  // TODO: Add assertion
});

test('Test assignee_email email validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Enter invalid email
  await page.fill('email[name="assignee_email"]', 'invalid-email');
  // Verify validation error
  // TODO: Add assertion
  // Enter valid email
  await page.fill('email[name="assignee_email"]', 'valid@example.com');
  // Verify error clears
  // TODO: Add assertion
});

test('Test email email validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Enter invalid email
  await page.fill('input[placeholder="Enter email"]', 'invalid-email');
  // Verify validation error
  // TODO: Add assertion
  // Enter valid email
  await page.fill('input[placeholder="Enter email"]', 'valid@example.com');
  // Verify error clears
  // TODO: Add assertion
});

test('Test Campaign Owner email validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Enter invalid email
  await page.fill('input[name="Campaign Owner"]', 'invalid-email');
  // Verify validation error
  // TODO: Add assertion
  // Enter valid email
  await page.fill('input[name="Campaign Owner"]', 'valid@example.com');
  // Verify error clears
  // TODO: Add assertion
});

test('Test phoneNumber phone validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Enter too short phone
  await page.fill('tel[name="phoneNumber"]', '123');
  // Verify validation error
  // TODO: Add assertion
  // Enter valid phone with country code
  await page.fill('tel[name="phoneNumber"]', '+1234567890');
  // Verify acceptance
  // TODO: Add assertion
});

test('Test name phone validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Enter too short phone
  await page.fill('tel[name="name"]', '123');
  // Verify validation error
  // TODO: Add assertion
  // Enter valid phone with country code
  await page.fill('tel[name="name"]', '+1234567890');
  // Verify acceptance
  // TODO: Add assertion
});

test('Test email email validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Enter invalid email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'invalid-email');
  // Verify validation error
  // TODO: Add assertion
  // Enter valid email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'valid@example.com');
  // Verify error clears
  // TODO: Add assertion
});

test('Test manager_emails email validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Enter invalid email
  await page.fill('email[name="manager_emails"]', 'invalid-email');
  // Verify validation error
  // TODO: Add assertion
  // Enter valid email
  await page.fill('email[name="manager_emails"]', 'valid@example.com');
  // Verify error clears
  // TODO: Add assertion
});

test('Test internal_team_emails email validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Enter invalid email
  await page.fill('email[name="internal_team_emails"]', 'invalid-email');
  // Verify validation error
  // TODO: Add assertion
  // Enter valid email
  await page.fill('email[name="internal_team_emails"]', 'valid@example.com');
  // Verify error clears
  // TODO: Add assertion
});

test('Test domain dropdown functionality', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Click domain dropdown
  await page.click('select[name="domain"]');
  // Verify dropdown opens
  // TODO: Add assertion
  // Select first option
  await page.selectOption('select[name="domain"]', 'option_1');
  // Verify selection
  // TODO: Add assertion
  // Select different option
  await page.selectOption('select[name="domain"]', 'option_2');
  // Verify selection changes
  // TODO: Add assertion
});

test('Test as dropdown functionality', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Click as dropdown
  await page.click('select[name="as"]');
  // Verify dropdown opens
  // TODO: Add assertion
  // Select first option
  await page.selectOption('select[name="as"]', 'option_1');
  // Verify selection
  // TODO: Add assertion
  // Select different option
  await page.selectOption('select[name="as"]', 'option_2');
  // Verify selection changes
  // TODO: Add assertion
});

test('Test assignee_tat email validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Enter invalid email
  await page.fill('input[name="assignee_tat"]', 'invalid-email');
  // Verify validation error
  // TODO: Add assertion
  // Enter valid email
  await page.fill('input[name="assignee_tat"]', 'valid@example.com');
  // Verify error clears
  // TODO: Add assertion
});

test('Test mobile phone validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Enter too short phone
  await page.fill('tel[name="mobile"]', '123');
  // Verify validation error
  // TODO: Add assertion
  // Enter valid phone with country code
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Verify acceptance
  // TODO: Add assertion
});

test('Test max_password_history_count email validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Enter invalid email
  await page.fill('input[name="max_password_history_count"]', 'invalid-email');
  // Verify validation error
  // TODO: Add assertion
  // Enter valid email
  await page.fill('input[name="max_password_history_count"]', 'valid@example.com');
  // Verify error clears
  // TODO: Add assertion
});

test('Test gateways email validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Enter invalid email
  await page.fill('input[name="gateways"]', 'invalid-email');
  // Verify validation error
  // TODO: Add assertion
  // Enter valid email
  await page.fill('input[name="gateways"]', 'valid@example.com');
  // Verify error clears
  // TODO: Add assertion
});

test('Test email email validation', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Enter invalid email
  await page.fill('input[placeholder="Enter Email Address"]', 'invalid-email');
  // Verify validation error
  // TODO: Add assertion
  // Enter valid email
  await page.fill('input[placeholder="Enter Email Address"]', 'valid@example.com');
  // Verify error clears
  // TODO: Add assertion
});

test('Test prdMerchantId dropdown functionality', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Click prdMerchantId dropdown
  await page.click('input[name="prdMerchantId"]');
  // Verify dropdown opens
  // TODO: Add assertion
  // Select first option
  await page.selectOption('input[name="prdMerchantId"]', 'option_1');
  // Verify selection
  // TODO: Add assertion
  // Select different option
  await page.selectOption('input[name="prdMerchantId"]', 'option_2');
  // Verify selection changes
  // TODO: Add assertion
});

test('Test general section', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Verify 125 fields visible in section
  // TODO: Add assertion
});

test('Test customer_information section', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Verify 7 fields visible in section
  // TODO: Add assertion
});

test('Test payment_methods section', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Verify 8 fields visible in section
  // TODO: Add assertion
});

test('Test advanced_options section', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Verify 12 fields visible in section
  // TODO: Add assertion
});

test('Test mandate_payment_options section', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Verify 2 fields visible in section
  // TODO: Add assertion
});

test('Test basic_payment_information section', async ({ page }) => {
  // Open form
  await page.goto('/');
  // Verify 1 fields visible in section
  // TODO: Add assertion
});

test('Fill complete AdminUsersList form', async ({ page }) => {
  // Navigate to AdminUsersList
  await page.goto('/');
  // Open create form
  // Fill general section
  // Fill assignee_username
  await page.fill('input[name="assignee_username"]', 'Test assignee_username');
  // Fill usermessage
  await page.fill('input[name="usermessage"]', 'Test usermessage');
  // Fill userName
  await page.fill('//input[@name="userName"]', 'Test userName');
  // Fill name
  await page.fill('input[placeholder="Enter Signatory Full Name"]', 'Test name');
  // Fill acc_no
  await page.fill('input[name="acc_no"]', 'Test acc_no');
  // Fill editable
  await page.fill('//input[@name="editable"]', 'Test editable');
  // Fill actionables
  await page.fill('input[name="actionables"]', 'Test actionables');
  // Fill tradeName
  await page.fill('input[name="tradeName"]', 'Test tradeName');
  // Fill associateId
  await page.fill('input[name="associateId"]', 'Test associateId');
  // Fill full_name
  await page.fill('input[name="full_name"]', 'Test full_name');
  // Fill config
  await page.fill('input[name="config"]', 'Test config');
  // Fill countryCode
  await page.fill('input[name="countryCode"]', 'Test countryCode');
  // Fill config_name
  await page.fill('input[name="config_name"]', 'Test config_name');
  // Fill Campaign Owner
  await page.fill('input[name="Campaign Owner"]', 'test@example.com');
  // Fill is_mimir_rca_correct
  await page.fill('input[name="is_mimir_rca_correct"]', 'Test is_mimir_rca_correct');
  // Fill boardName
  await page.fill('input[name="boardName"]', 'Test boardName');
  // Fill errorMessage
  await page.fill('input[name="errorMessage"]', 'Test errorMessage');
  // Fill category
  await page.fill('//input[@name="category"]', 'Test category');
  // Fill new_scenario_name
  await page.fill('input[name="new_scenario_name"]', 'Test new_scenario_name');
  // Fill ui_configs.is_hidden
  await page.fill('input[name="ui_configs.is_hidden"]', 'Test ui_configs.is_hidden');
  // Fill usecase
  await page.fill('//input[@name="usecase"]', 'Test usecase');
  // Fill task_name
  await page.fill('input[placeholder="Alert Name"]', 'Test task_name');
  // Fill mid
  await page.fill('input[name="mid"]', 'Test mid');
  // Fill manager
  await page.fill('input[name="manager"]', 'Test manager');
  // Fill bank
  await page.fill('input[placeholder="Enter Bank"]', 'Test bank');
  // Fill ui_configs.auto_apply
  await page.fill('input[name="ui_configs.auto_apply"]', 'Test ui_configs.auto_apply');
  // Fill cvv
  await page.fill('//input[@name="cvv"]', 'Test cvv');
  // Fill header
  await page.fill('//input[@name="header"]', 'Test header');
  // Fill merchant_name
  await page.fill('input[name="merchant_name"]', 'Test merchant_name');
  // Fill task_name
  await page.fill('input[name="task_name"]', 'Test task_name');
  // Fill bankValue
  await page.fill('input[placeholder="Enter Bank Value"]', 'Test bankValue');
  // Fill skipCAC
  await page.fill('//input[@name="skipCAC"]', 'Test skipCAC');
  // Fill aclSelection
  await page.fill('input[name="aclSelection"]', 'Test aclSelection');
  // Fill ifsc_code
  await page.fill('//input[@name="ifsc_code"]', 'Test ifsc_code');
  // Fill payoutMid
  await page.fill('input[name="payoutMid"]', 'Test payoutMid');
  // Fill is_active
  await page.fill('input[name="is_active"]', 'Test is_active');
  // Fill is_approved
  await page.fill('input[name="is_approved"]', 'Test is_approved');
  // Fill httpCode
  await page.fill('input[name="httpCode"]', 'Test httpCode');
  // Fill holder_name
  await page.fill('input[name="holder_name"]', 'Test holder_name');
  // Fill ops_completion_status
  await page.fill('input[name="ops_completion_status"]', 'Test ops_completion_status');
  // Fill org_entity_id
  await page.fill('input[name="org_entity_id"]', 'Test org_entity_id');
  // Fill address
  await page.fill('//input[@name="address"]', 'Test address');
  // Fill legalName
  await page.fill('input[name="legalName"]', 'Test legalName');
  // Fill errorInfoLink
  await page.fill('//input[@name="errorInfoLink"]', 'Test errorInfoLink');
  // Fill name
  await page.fill('tel[name="name"]', '+1234567890');
  // Fill body
  await page.fill('//input[@name="body"]', 'Test body');
  // Fill title
  await page.fill('//input[@name="title"]', 'Test title');
  // Fill errorCode
  await page.fill('//input[@name="errorCode"]', 'Test errorCode');
  // Fill name
  await page.fill('//input[@name="name"]', 'Test name');
  // Fill gstin
  await page.fill('input[placeholder="Enter GSTIN"]', 'Test gstin');
  // Fill minimum_charge_val
  await page.fill('input[name="minimum_charge_val"]', 'Test minimum_charge_val');
  // Fill Payment_Form_Id
  await page.fill('input[name="Payment_Form_Id"]', 'Test Payment_Form_Id');
  // Fill domainType
  await page.fill('input[name="domainType"]', 'Test domainType');
  // Fill resellerId
  await page.fill('input[placeholder="Enter Reseller ID"]', 'Test resellerId');
  // Fill brand
  await page.fill('input[name="brand"]', 'Test brand');
  // Fill pocIds
  await page.fill('//input[@name="pocIds"]', 'Test pocIds');
  // Fill mainTitle
  await page.fill('input[name="mainTitle"]', 'Test mainTitle');
  // Fill merchantId
  await page.fill('input[placeholder="Enter PG Merchant Id"]', 'Test merchantId');
  // Fill mail_input
  await page.fill('//input[@name="mail_input"]', 'Test mail_input');
  // Fill domain
  await page.fill('select[name="domain"]', 'Test domain');
  // Fill merchantLegalName
  await page.fill('input[name="merchantLegalName"]', 'Test merchantLegalName');
  // Fill lastUpdatedProvider
  await page.fill('input[name="lastUpdatedProvider"]', '2024-12-31');
  // Fill workspaceId
  await page.fill('input[name="workspaceId"]', 'Test workspaceId');
  // Fill group_id
  await page.fill('input[name="group_id"]', 'Test group_id');
  // Fill retargetLoanMarketPlace
  await page.fill('input[name="retargetLoanMarketPlace"]', 'Test retargetLoanMarketPlace');
  // Fill name
  await page.fill('input[placeholder="Enter Organisation Name"]', 'Test name');
  // Fill as
  await page.fill('select[name="as"]', 'Test as');
  // Fill reason
  await page.fill('//input[@name="reason"]', 'Test reason');
  // Fill buttonText
  await page.fill('//input[@name="buttonText"]', 'Test buttonText');
  // Fill merchantName
  await page.fill('input[name="merchantName"]', 'Test merchantName');
  // Fill scriptTime
  await page.fill('input[name="scriptTime"]', 'Test scriptTime');
  // Fill login_days_limit
  await page.fill('input[name="login_days_limit"]', 'Test login_days_limit');
  // Fill ops_status
  await page.fill('input[name="ops_status"]', 'Test ops_status');
  // Fill product_name
  await page.fill('input[name="product_name"]', 'Test product_name');
  // Fill assignee_tat
  await page.fill('input[name="assignee_tat"]', 'test@example.com');
  // Fill entity_type
  await page.fill('input[name="entity_type"]', 'Test entity_type');
  // Fill entityType
  await page.fill('input[name="entityType"]', 'Test entityType');
  // Fill expiry
  await page.fill('input[name="expiry"]', 'Test expiry');
  // Fill agreement_pdf
  await page.fill('input[name="agreement_pdf"]', 'Test agreement_pdf');
  // Fill sub_entity_id
  await page.fill('input[name="sub_entity_id"]', 'Test sub_entity_id');
  // Fill enableAutomaticRetry
  await page.fill('input[name="enableAutomaticRetry"]', 'Test enableAutomaticRetry');
  // Fill tenure
  await page.fill('input[placeholder="Enter tenure"]', 'Test tenure');
  // Fill name
  await page.fill('input[placeholder="Eg. Flight-Rule"]', 'Test name');
  // Fill role
  await page.fill('input[name="role"]', 'Test role');
  // Fill txnIdCustomPrefix
  await page.fill('input[name="txnIdCustomPrefix"]', 'Test txnIdCustomPrefix');
  // Fill mobile
  await page.fill('tel[name="mobile"]', '+1234567890');
  // Fill technicalError
  await page.fill('//input[@name="technicalError"]', 'Test technicalError');
  // Fill bene_name
  await page.fill('input[name="bene_name"]', 'Test bene_name');
  // Fill tps
  await page.fill('//input[@name="tps"]', 'Test tps');
  // Fill testMode
  await page.fill('//input[@name="testMode"]', 'Test testMode');
  // Fill designation
  await page.fill('input[name="designation"]', 'Test designation');
  // Fill isActive
  await page.fill('input[name="isActive"]', 'Test isActive');
  // Fill avatar
  await page.fill('input[name="avatar"]', 'Test avatar');
  // Fill max_password_history_count
  await page.fill('input[name="max_password_history_count"]', 'test@example.com');
  // Fill name
  await page.fill('input[placeholder="Config Name"]', 'Test name');
  // Fill is_mimir_rca_correct_comment
  await page.fill('input[name="is_mimir_rca_correct_comment"]', 'Test is_mimir_rca_correct_comment');
  // Fill id
  await page.fill('input[placeholder="Id"]', 'Test id');
  // Fill payment_sub_entity
  await page.fill('input[name="payment_sub_entity"]', 'Test payment_sub_entity');
  // Fill enableAutomatedRetargeting
  await page.fill('input[name="enableAutomatedRetargeting"]', 'Test enableAutomatedRetargeting');
  // Fill mobileNumber
  await page.fill('//input[@name="mobileNumber"]', 'Test mobileNumber');
  // Fill team
  await page.fill('input[name="team"]', 'Test team');
  // Fill alert_mode
  await page.fill('input[name="alert_mode"]', 'Test alert_mode');
  // Fill resellerId
  await page.fill('input[name="resellerId"]', 'Test resellerId');
  // Fill rejection_desc
  await page.fill('input[name="rejection_desc"]', 'Test rejection_desc');
  // Fill searchTable
  await page.fill('input[placeholder="Search "]', 'Test searchTable');
  // Fill mobileVersion
  await page.fill('input[name="mobileVersion"]', 'Test mobileVersion');
  // Fill time
  await page.fill('//input[@name="time"]', 'Test time');
  // Fill merchantCategoryCode
  await page.fill('input[placeholder="Enter Merchant Category Code"]', 'Test merchantCategoryCode');
  // Fill choose_custom
  await page.fill('//input[@name="choose_custom"]', 'Test choose_custom');
  // Fill isScriptScheduled
  await page.fill('input[name="isScriptScheduled"]', 'Test isScriptScheduled');
  // Fill entity_id
  await page.fill('//input[@name="entity_id"]', 'Test entity_id');
  // Fill eligibleCountryCodes
  await page.fill('input[name="eligibleCountryCodes"]', 'Test eligibleCountryCodes');
  // Fill rule_dsl.payment_instrument
  await page.fill('input[name="rule_dsl.payment_instrument"]', 'Test rule_dsl.payment_instrument');
  // Fill configName
  await page.fill('input[name="configName"]', 'Test configName');
  // Fill contextTitle
  await page.fill('input[name="contextTitle"]', 'Test contextTitle');
  // Fill tableSegmentType
  await page.fill('input[name="tableSegmentType"]', 'Test tableSegmentType');
  // Fill hdfcIvrEnabled
  await page.fill('input[name="hdfcIvrEnabled"]', 'Test hdfcIvrEnabled');
  // Fill feedbackText
  await page.fill('input[name="feedbackText"]', 'Test feedbackText');
  // Fill file_type
  await page.fill('input[name="file_type"]', 'Test file_type');
  // Fill access
  await page.fill('input[name="access"]', 'Test access');
  // Fill tenantId
  await page.fill('input[name="tenantId"]', 'Test tenantId');
  // Fill eligibleProductSkus
  await page.fill('input[name="eligibleProductSkus"]', 'Test eligibleProductSkus');
  // Fill customRegex
  await page.fill('//input[@name="customRegex"]', 'Test customRegex');
  // Fill merchantCategoryCode
  await page.fill('input[name="merchantCategoryCode"]', 'Test merchantCategoryCode');
  // Fill prdMerchantId
  await page.fill('input[name="prdMerchantId"]', 'Test prdMerchantId');
  // Fill customer_information section
  // Fill assignee_email
  await page.fill('email[name="assignee_email"]', 'test@example.com');
  // Fill email
  await page.fill('input[placeholder="Enter email"]', 'test@example.com');
  // Fill phoneNumber
  await page.fill('tel[name="phoneNumber"]', '+1234567890');
  // Fill email
  await page.fill('input[placeholder="Enter Signatory Email"]', 'test@example.com');
  // Fill manager_emails
  await page.fill('email[name="manager_emails"]', 'test@example.com');
  // Fill internal_team_emails
  await page.fill('email[name="internal_team_emails"]', 'test@example.com');
  // Fill email
  await page.fill('input[placeholder="Enter Email Address"]', 'test@example.com');
  // Fill payment_methods section
  // Fill cardIssuerCountry
  await page.fill('input[name="cardIssuerCountry"]', 'Test cardIssuerCountry');
  // Fill retargetUPI
  await page.fill('//input[@name="retargetUPI"]', 'Test retargetUPI');
  // Fill retargetWallet
  await page.fill('input[name="retargetWallet"]', 'Test retargetWallet');
  // Fill extendedCardType
  await page.fill('input[name="extendedCardType"]', 'Test extendedCardType');
  // Fill cardFingerprint
  await page.fill('input[name="cardFingerprint"]', 'Test cardFingerprint');
  // Fill gatewayEmiCode
  await page.fill('input[name="gatewayEmiCode"]', 'Test gatewayEmiCode');
  // Fill cardNumber
  await page.fill('input[name="cardNumber"]', 'Test cardNumber');
  // Fill emiSupported
  await page.fill('input[name="emiSupported"]', 'Test emiSupported');
  // Fill advanced_options section
  // Fill udf8
  await page.fill('input[name="udf8"]', 'Test udf8');
  // Fill udf9
  await page.fill('input[name="udf9"]', 'Test udf9');
  // Fill gateway
  await page.fill('input[name="gateway"]', 'Test gateway');
  // Fill udf7
  await page.fill('input[name="udf7"]', 'Test udf7');
  // Fill udf1
  await page.fill('input[name="udf1"]', 'Test udf1');
  // Fill udf6
  await page.fill('input[name="udf6"]', 'Test udf6');
  // Fill udf5
  await page.fill('input[name="udf5"]', 'Test udf5');
  // Fill udf4
  await page.fill('input[name="udf4"]', 'Test udf4');
  // Fill offer_codes
  await page.fill('input[name="offer_codes"]', 'Test offer_codes');
  // Fill udf3
  await page.fill('input[name="udf3"]', 'Test udf3');
  // Fill udf10
  await page.fill('input[name="udf10"]', 'Test udf10');
  // Fill gateways
  await page.fill('input[name="gateways"]', 'test@example.com');
  // Fill mandate_payment_options section
  // Fill shouldConsiderCardExpiryAsMandateEndDate
  await page.fill('input[name="shouldConsiderCardExpiryAsMandateEndDate"]', '2024-12-31');
  // Fill mandateId
  await page.fill('input[name="mandateId"]', '2024-12-31');
  // Fill basic_payment_information section
  // Fill minAmount
  await page.fill('//input[@name="minAmount"]', '100.00');
  // Submit complete form
  await page.click('button[type='submit']');
  // Verify successful submission
  // TODO: Add assertion
});

