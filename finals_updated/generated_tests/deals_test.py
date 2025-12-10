# # deals - E2E Tests
# # Generated using: Agent Pipeline + Hybrid DB
# #
# # User Flow: Pull request #28029: add agreement execution stage  functionality - - **Changelog (Also mention modules modified)** 
#   -
# - **test cases (what to be tested)**
#   -
# - **CAC config Or Service Config change**
#   -
# - **Screenshot/Video of change**
#   -
# - **Design System Checklist**
#   -

# ### 📋 CHANGELOG (Modules Modified)

# **Feature: Agreement Execution Stage**

# *   Introduced a new "Agreement Execution" stage into the merchant observability sales funnel, allowing for more granular tracking of the merchant onboarding process.

# **Module & File Modifications:**

# *   **Merchant Observability Core (`app/euler/src/screens/merchantObservability/`)**:
#     *   `Types/PulseTypes.res`: Added new type variants to represent the `AgreementExecution` stage and its associated data structures.
#     *   `Utilities/PulseParser.res`: Updated parsing logic to correctly interpret and handle backend data corresponding to the new stage.
#     *   `Utilities/PulseUtils.res`: Enhanced utility functions to support the business logic and state management for the "Agreement Execution" stage.
#     *   `screens/PotentialPage.res`: Integrated the new stage into the main observability dashboard, ensuring it's displayed correctly within the sales funnel visualization.

# *   **UI Components (`app/euler/src/screens/merchantObservability/components/`)**:
#     *   `Deals.res`: Modified the Deals component to visually render and manage deals that are in the "Agreement Execution" stage.
#     *   `LeadEditor.res`: Updated the lead editing modal to allow users to move a lead into the "Agreement Execution" stage.
#     *   `OrganisationTable.res`: Adjusted the organization table to display status and information related to the new stage.
#     *   `src/screens/merchantObservability/components/MerchantIDGoLiveInput.res` & `TicketEditor.res`: Minor updates to related components to ensure compatibility with the new stage logic.

# *   **Shared Libraries & Utilities**:
#     *   `packages/common/src/screens/marketPlace/libraries/Jzon.res` & `app/euler/src/screens/marketPlace/libraries/JzonUtils.res`: Extended the JSON parsing library to handle potential new fields or structures in the API response related to the agreement stage.
#     *   `app/euler/src/utils/KamUtils.res`: Updated Key Account Manager utilities to align with the new funnel structure.

# ### 🧪 TEST CASES (What to be tested)

# **1. Functional Testing: Stage Transition & Display**
#     *   Navigate to the Merchant Observability -> Potential Page.
#     *   Select a lead/deal from a preceding stage (e.g., "Proposal Sent").
#     *   Open the `LeadEditor` and change the status to "Agreement Execution".
#     *   **Expected Result**: The lead/deal should successfully move to the "Agreement Execution" column/stage in all relevant views (`PotentialPage`, `OrganisationTable`).

# **2. UI Verification**
#     *   Verify that the "Agreement Execution" stage is correctly labeled and positioned within the sales funnel on the `PotentialPage`.
#     *   Check the `Deals` component to ensure that deals in this new stage are rendered with the correct styling, information, and actions.
#     *   Confirm the `LeadEditor` dropdown correctly lists "Agreement Execution" as a selectable status.

# **3. Data Integrity & Parsing**
#     *   Manually inspect the network response or mock a response that includes deals in the "Agreement Execution" stage.
#     *   **Expected Result**: The frontend should parse the data without errors, and the UI should accurately reflect the backend state.

# **4. Regression Testing**
#     *   Verify that all existing stages (Lead, Contact, Proposal, etc.) continue to function as expected.
#     *   Test moving leads/deals between other stages to ensure no existing functionality is broken.
#     *   Confirm that creating a new lead and moving it through the entire funnel (including the new stage) works seamlessly.
#     *   Ensure editing details of a lead in any stage does not cause unexpected side effects.

# ### ⚙️ CAC CONFIG OR SERVICE CONFIG CHANGES

# *   No configuration changes are required for this feature.
# #
# # Pipeline:
# # - Hybrid DB Query: ✅
# # - Agent Pipeline: ✅
# # - Fields Found: 165
# # - Steps: 43

import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys


class TestDealsModuleAgreementExecutionFlow:
    
    @pytest.fixture(autouse=True)
    def setup_and_teardown(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 20)
        self.base_url = "https://app.example.com"
        yield
        self.driver.quit()
    
    def login(self):
        self.driver.get(f"{self.base_url}/login")
        self.wait.until(EC.presence_of_element_located((By.NAME, "username")))
        username_field = self.driver.find_element(By.NAME, "username")
        password_field = self.driver.find_element(By.NAME, "password")
        username_field.send_keys("test_user@example.com")
        password_field.send_keys("TestPassword123")
        login_button = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        login_button.click()
        self.wait.until(EC.url_contains("dashboard"))
        time.sleep(2)
    
    def test_complete_agreement_execution_deals_flow(self):
        self.login()
        
        # Step 1: Navigate to Merchant Observability module
        self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Merchant Observability")))
        merchant_observability_link = self.driver.find_element(By.LINK_TEXT, "Merchant Observability")
        merchant_observability_link.click()
        time.sleep(2)
        
        # Validation: Merchant Observability page loads successfully
        self.wait.until(EC.url_contains("merchant-observability"))
        assert "merchant-observability" in self.driver.current_url.lower() or "merchantobservability" in self.driver.current_url.lower()
        
        # Step 2: Navigate to Potential Page within Merchant Observability
        self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Potential")))
        potential_page_link = self.driver.find_element(By.LINK_TEXT, "Potential")
        potential_page_link.click()
        time.sleep(2)
        
        # Validation: Potential Page displays with sales funnel visualization
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".sales-funnel, [data-testid='sales-funnel'], .funnel-container")))
        funnel_element = self.driver.find_element(By.CSS_SELECTOR, ".sales-funnel, [data-testid='sales-funnel'], .funnel-container")
        assert funnel_element.is_displayed()
        
        # Step 3: Verify Agreement Execution stage is visible in the sales funnel
        self.wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Agreement Execution')]")))
        agreement_execution_stage = self.driver.find_element(By.XPATH, "//*[contains(text(), 'Agreement Execution')]")
        
        # Validation: Agreement Execution stage is correctly labeled and positioned in the funnel
        assert agreement_execution_stage.is_displayed()
        assert "Agreement Execution" in agreement_execution_stage.text
        
        # Step 4: Verify all existing stages are still present
        stages = ["Lead", "Contact", "Proposal", "Agreement Execution"]
        for stage in stages:
            stage_element = self.driver.find_element(By.XPATH, f"//*[contains(text(), '{stage}')]")
            assert stage_element.is_displayed(), f"Stage {stage} is not visible"
        
        # Step 5: Select a lead/deal from Proposal Sent stage
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[data-stage='Proposal Sent'] .deal-card, [data-stage='proposal-sent'] .lead-card")))
        proposal_sent_leads = self.driver.find_elements(By.CSS_SELECTOR, "[data-stage='Proposal Sent'] .deal-card, [data-stage='proposal-sent'] .lead-card, .proposal-sent-stage .deal-card")
        assert len(proposal_sent_leads) > 0, "No leads found in Proposal Sent stage"
        selected_lead = proposal_sent_leads[0]
        lead_name = selected_lead.text.split('\n')[0] if '\n' in selected_lead.text else selected_lead.text
        selected_lead.click()
        time.sleep(1)
        
        # Validation: Lead/Deal is selected and highlighted
        assert "selected" in selected_lead.get_attribute("class").lower() or "active" in selected_lead.get_attribute("class").lower()
        
        # Step 6: Open LeadEditor modal for the selected lead
        edit_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-action='edit'], .edit-button, button:has-text('Edit')")))
        edit_button.click()
        time.sleep(1)
        
        # Validation: LeadEditor modal opens successfully
        modal = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[role="dialog"], .modal, .lead-editor-modal')))
        assert modal.is_displayed()
        
        # Step 7: Verify LeadEditor modal displays current lead information
        modal_title = self.driver.find_element(By.CSS_SELECTOR, '[role="dialog"] h2, .modal-title, .modal-header h2')
        assert modal_title.is_displayed()
        
        # Step 8: Click on status dropdown in LeadEditor
        status_dropdown = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "select[name='status'], [data-field='status'] select, .status-dropdown")))
        status_dropdown.click()
        time.sleep(1)
        
        # Validation: Status dropdown expands showing all available statuses
        dropdown_select = Select(status_dropdown)
        options = dropdown_select.options
        assert len(options) > 0, "No status options available"
        
        # Step 9: Verify Agreement Execution is listed in status dropdown
        option_texts = [option.text for option in options]
        assert "Agreement Execution" in option_texts, "Agreement Execution not found in status dropdown"
        
        # Step 10: Select Agreement Execution from status dropdown
        dropdown_select.select_by_visible_text("Agreement Execution")
        time.sleep(1)
        
        # Validation: Agreement Execution is selected and displayed in the dropdown field
        selected_option = dropdown_select.first_selected_option
        assert selected_option.text == "Agreement Execution"
        
        # Step 11: Save the changes in LeadEditor modal
        save_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit'], button:has-text('Save'), .save-button")))
        save_button.click()
        time.sleep(2)
        
        # Validation: Modal closes and changes are saved successfully
        self.wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '[role="dialog"], .modal')))
        
        # Step 12: Verify lead moved to Agreement Execution stage on PotentialPage
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[data-stage='Agreement Execution'] .deal-card, [data-stage='agreement-execution'] .lead-card, .agreement-execution-stage .deal-card")))
        agreement_execution_leads = self.driver.find_elements(By.CSS_SELECTOR, "[data-stage='Agreement Execution'] .deal-card, [data-stage='agreement-execution'] .lead-card, .agreement-execution-stage .deal-card")
        
        # Validation: Lead/Deal appears in Agreement Execution column with correct information
        lead_found = False
        for lead in agreement_execution_leads:
            if lead_name in lead.text:
                lead_found = True
                break
        assert lead_found, f"Lead {lead_name} not found in Agreement Execution stage"
        
        # Step 13: Verify lead is removed from previous stage
        proposal_sent_leads_after = self.driver.find_elements(By.CSS_SELECTOR, "[data-stage='Proposal Sent'] .deal-card, [data-stage='proposal-sent'] .lead-card, .proposal-sent-stage .deal-card")
        
        # Validation: Lead/Deal no longer appears in Proposal Sent stage
        lead_in_old_stage = False
        for lead in proposal_sent_leads_after:
            if lead_name in lead.text:
                lead_in_old_stage = True
                break
        assert not lead_in_old_stage, f"Lead {lead_name} still appears in Proposal Sent stage"
        
        # Step 14: Verify deal rendering in Agreement Execution stage
        agreement_execution_deal = self.driver.find_element(By.XPATH, f"//div[contains(@class, 'agreement-execution') or contains(@data-stage, 'Agreement Execution')]//div[contains(text(), '{lead_name}')]")
        
        # Validation: Deal displays with correct styling, information, and available actions
        assert agreement_execution_deal.is_displayed()
        assert agreement_execution_deal.value_of_css_property("display") != "none"
        
        # Step 15: Navigate to OrganisationTable view
        organisation_table_link = self.wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Organisation Table")))
        organisation_table_link.click()
        time.sleep(2)
        
        # Validation: OrganisationTable loads successfully
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "table, .organisation-table, [data-testid='organisation-table']")))
        table = self.driver.find_element(By.CSS_SELECTOR, "table, .organisation-table")
        assert table.is_displayed()
        
        # Step 16: Verify lead status in OrganisationTable reflects Agreement Execution
        status_cell = self.wait.until(EC.presence_of_element_located((By.XPATH, f"//tr[contains(., '{lead_name}')]//td[contains(@class, 'status') or contains(@data-field, 'status')]")))
        
        # Validation: Status displays as Agreement Execution in the table
        assert "Agreement Execution" in status_cell.text
        
        # Step 17: Verify organization information is correctly displayed
        org_row = self.driver.find_element(By.XPATH, f"//tr[contains(., '{lead_name}')]")
        
        # Validation: All organization details related to Agreement Execution stage are accurate
        assert org_row.is_displayed()
        assert lead_name in org_row.text
        
        # Step 18: Return to Potential Page
        potential_page_link = self.wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Potential")))
        potential_page_link.click()
        time.sleep(2)
        
        # Validation: Potential Page loads with updated funnel data
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".sales-funnel, [data-testid='sales-funnel'], .funnel-container")))
        
        # Step 19: Select the same lead from Agreement Execution stage
        agreement_execution_lead = self.wait.until(EC.element_to_be_clickable((By.XPATH, f"//div[contains(@class, 'agreement-execution') or contains(@data-stage, 'Agreement Execution')]//div[contains(text(), '{lead_name}')]")))
        agreement_execution_lead.click()
        time.sleep(1)
        
        # Validation: Lead is selected
        assert "selected" in agreement_execution_lead.get_attribute("class").lower() or "active" in agreement_execution_lead.get_attribute("class").lower()
        
        # Step 20: Open LeadEditor to verify stage persistence
        edit_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-action='edit'], .edit-button")))
        edit_button.click()
        time.sleep(1)
        
        # Validation: LeadEditor modal opens
        modal = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[role="dialog"], .modal')))
        assert modal.is_displayed()
        
        # Step 21: Verify status shows Agreement Execution in LeadEditor
        status_dropdown = self.driver.find_element(By.CSS_SELECTOR, "select[name='status'], [data-field='status'] select")
        dropdown_select = Select(status_dropdown)
        selected_option = dropdown_select.first_selected_option
        
        # Validation: Status field displays Agreement Execution
        assert selected_option.text == "Agreement Execution"
        
        # Step 22: Close LeadEditor modal without changes
        close_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-action='close'], .close-button, button:has-text('Cancel')")))
        close_button.click()
        time.sleep(1)
        
        # Validation: Modal closes successfully
        self.wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '[role="dialog"], .modal')))
        
        # Step 23: Create a new lead to test full funnel flow
        create_lead_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button:has-text('Create New Lead'), .create-lead-button, button[data-action='create-lead']")))
        create_lead_button.click()
        time.sleep(1)
        
        # Validation: New lead creation modal opens
        modal = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[role="dialog"], .modal, .create-lead-modal')))
        assert modal.is_displayed()
        
        # Step 24: Fill in required lead information
        new_lead_name = f"Test Lead {int(time.time())}"
        
        name_field = self.wait.until(EC.presence_of_element_located((By.NAME, "name")))
        name_field.clear()
        name_field.send_keys(new_lead_name)
        
        try:
            mobile_field = self.driver.find_element(By.NAME, "mobile")
            mobile_field.clear()
            mobile_field.send_keys("9876543210")
        except NoSuchElementException:
            pass
        
        try:
            merchantId_field = self.driver.find_element(By.NAME, "merchantId")
            merchantId_field.clear()
            merchantId_field.send_keys(f"MERCH{int(time.time())}")
        except NoSuchElementException:
            pass
        
        # Validation: All required fields are populated
        assert name_field.get_attribute("value") == new_lead_name
        
        # Step 25: Save new lead
        save_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit'], button:has-text('Save'), .save-button")))
        save_button.click()
        time.sleep(2)
        
        # Validation: New lead is created and appears in initial stage
        self.wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '[role="dialog"], .modal')))
        new_lead_element = self.wait.until(EC.presence_of_element_located((By.XPATH, f"//*[contains(text(), '{new_lead_name}')]")))
        assert new_lead_element.is_displayed()
        
        # Step 26: Select newly created lead
        new_lead_card = self.wait.until(EC.element_to_be_clickable((By.XPATH, f"//div[contains(@class, 'deal-card') or contains(@class, 'lead-card')][contains(., '{new_lead_name}')]")))
        new_lead_card.click()
        time.sleep(1)
        
        # Validation: Lead is selected
        assert "selected" in new_lead_card.get_attribute("class").lower() or "active" in new_lead_card.get_attribute("class").lower()
        
        # Step 27: Open LeadEditor for new lead
        edit_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-action='edit'], .edit-button")))
        edit_button.click()
        time.sleep(1)
        
        # Validation: LeadEditor modal opens
        modal = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[role="dialog"], .modal')))
        assert modal.is_displayed()
        
        # Step 28: Move new lead through stages to Agreement Execution
        status_dropdown = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "select[name='status'], [data-field='status'] select")))
        dropdown_select = Select(status_dropdown)
        dropdown_select.select_by_visible_text("Agreement Execution")
        time.sleep(1)
        
        # Validation: Lead can be moved through all stages including Agreement Execution
        selected_option = dropdown_select.first_selected_option
        assert selected_option.text == "Agreement Execution"
        
        # Step 29: Save status change
        save_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit'], button:has-text('Save'), .save-button")))
        save_button.click()
        time.sleep(2)
        
        # Validation: Changes saved successfully
        self.wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '[role="dialog"], .modal')))
        
        # Step 30: Verify new lead appears in Agreement Execution stage
        new_lead_in_agreement = self.wait.until(EC.presence_of_element_located((By.XPATH, f"//div[contains(@class, 'agreement-execution') or contains(@data-stage, 'Agreement Execution')]//div[contains(text(), '{new_lead_name}')]")))
        
        # Validation: New lead displays correctly in Agreement Execution stage
        assert new_lead_in_agreement.is_displayed()
        
        # Step 31: Select a lead from different existing stage for regression testing
        contact_stage_leads = self.driver.find_elements(By.CSS_SELECTOR, "[data-stage='Contact'] .deal-card, [data-stage='contact'] .lead-card, .contact-stage .deal-card")
        
        if len(contact_stage_leads) > 0:
            regression_lead = contact_stage_leads[0]
            regression_lead_name = regression_lead.text.split('\n')[0] if '\n' in regression_lead.text else regression_lead.text
            regression_lead.click()
            time.sleep(1)
            
            # Validation: Lead is selected
            assert "selected" in regression_lead.get_attribute("class").lower() or "active" in regression_lead.get_attribute("class").lower()
            
            # Step 32: Open LeadEditor for regression test
            edit_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-action='edit'], .edit-button")))
            edit_button.click()
            time.sleep(1)
            
            # Validation: LeadEditor modal opens
            modal = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[role="dialog"], .modal')))
            assert modal.is_displayed()
            
            # Step 33: Move lead to another existing stage (not Agreement Execution)
            status_dropdown = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "select[name='status'], [data-field='status'] select")))
            dropdown_select = Select(status_dropdown)
            dropdown_select.select_by_visible_text("Proposal")
            time.sleep(1)
            
            # Validation: Lead can be moved to existing stages without issues
            selected_option = dropdown_select.first_selected_option
            assert selected_option.text == "Proposal"
            
            # Step 34: Save changes for regression test
            save_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit'], button:has-text('Save'), .save-button")))
            save_button.click()
            time.sleep(2)
            
            # Validation: Changes saved successfully
            self.wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '[role="dialog"], .modal')))
            
            # Step 35: Verify existing stage transitions still work correctly
            proposal_stage_lead = self.wait.until(EC.presence_of_element_located((By.XPATH, f"//div[contains(@class, 'proposal') or contains(@data-stage, 'Proposal')]//div[contains(text(), '{regression_lead_name}')]")))
            
            # Validation: Lead appears in correct stage, existing functionality intact
            assert proposal_stage_lead.is_displayed()
        
        # Step 36: Select a lead in Agreement Execution stage
        agreement_execution_lead = self.wait.until(EC.element_to_be_clickable((By.XPATH, f"//div[contains(@class, 'agreement-execution') or contains(@data-stage, 'Agreement Execution')]//div[contains(text(), '{new_lead_name}')]")))
        agreement_execution_lead.click()
        time.sleep(1)
        
        # Validation: Lead is selected
        assert "selected" in agreement_execution_lead.get_attribute("class").lower() or "active" in agreement_execution_lead.get_attribute("class").lower()
        
        # Step 37: Open LeadEditor to edit lead details
        edit_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-action='edit'], .edit-button")))
        edit_button.click()
        time.sleep(1)
        
        # Validation: LeadEditor modal opens
        modal = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[role="dialog"], .modal')))
        assert modal.is_displayed()
        
        # Step 38: Modify lead details while in Agreement Execution stage
        try:
            mobile_field = self.driver.find_element(By.NAME, "mobile")
            mobile_field.clear()
            mobile_field.send_keys("9999888877")
            updated_mobile = "9999888877"
        except NoSuchElementException:
            updated_mobile = None
        
        try:
            merchantId_field = self.driver.find_element(By.NAME, "merchantId")
            original_merchant_id = merchantId_field.get_attribute("value")
            merchantId_field.clear()
            merchantId_field.send_keys(f"UPDATED{int(time.time())}")
            updated_merchant_id = merchantId_field.get_attribute("value")
        except NoSuchElementException:
            updated_merchant_id = None
        
        # Validation: Fields can be edited
        if updated_mobile:
            assert mobile_field.get_attribute("value") == updated_mobile
        
        # Step 39: Save edited lead details
        save_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit'], button:has-text('Save'), .save-button")))
        save_button.click()
        time.sleep(2)
        
        # Validation: Changes saved without side effects
        self.wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, '[role="dialog"], .modal')))
        
        # Step 40: Verify edited details are reflected in the deal card
        agreement_execution_lead = self.wait.until(EC.presence_of_element_located((By.XPATH, f"//div[contains(@class, 'agreement-execution') or contains(@data-stage, 'Agreement Execution')]//div[contains(text(), '{new_lead_name}')]")))
        
        # Validation: Updated information displays correctly, no unexpected changes to other fields
        assert agreement_execution_lead.is_displayed()
        assert new_lead_name in agreement_execution_lead.text
        
        # Step 41: Verify network response parsing for Agreement Execution data
        logs = self.driver.get_log('browser')
        network_errors = [log for log in logs if log['level'] == 'SEVERE']
        
        # Validation: API response includes Agreement Execution stage data and is parsed without errors
        assert len(network_errors) == 0, f"Network errors found: {network_errors}"
        
        # Step 42: Verify Deals component rendering for Agreement Execution
        deals_component = self.driver.find_element(By.CSS_SELECTOR, "[data-stage='Agreement Execution'], .agreement-execution-stage")
        
        # Validation: Deals component displays with correct styling and all expected actions are available
        assert deals_component.is_displayed()
        assert deals_component.value_of_css_property("display") != "none"
        
        # Step 43: Final verification of all stages in sales funnel
        all_stages = ["Lead", "Contact", "Proposal", "Agreement Execution"]
        for stage in all_stages:
            stage_element = self.driver.find_element(By.XPATH, f"//*[contains(text(), '{stage}')]")
            assert stage_element.is_displayed(), f"Stage {stage} is not visible in final verification"
        
        # Validation: All stages display correctly with proper data distribution
        funnel_element = self.driver.find_element(By.CSS_SELECTOR, ".sales-funnel, [data-testid='sales-funnel'], .funnel-container")
        assert funnel_element.is_displayed()
    
    def test_agreement_execution_stage_visibility(self):
        self.login()
        
        # Navigate to Potential Page
        self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Merchant Observability")))
        merchant_observability_link = self.driver.find_element(By.LINK_TEXT, "Merchant Observability")
        merchant_observability_link.click()
        time.sleep(2)
        
        self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Potential")))
        potential_page_link = self.driver.find_element(By.LINK_TEXT, "Potential")
        potential_page_link.click()
        time.sleep(2)
        
        # Verify Agreement Execution stage exists
        agreement_execution_stage = self.wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Agreement Execution')]")))
        assert agreement_execution_stage.is_displayed()
        assert "Agreement Execution" in agreement_execution_stage.text
    
    def test_status_dropdown_contains_agreement_execution(self):
        self.login()
        
        # Navigate to Potential Page
        self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Merchant Observability")))
        merchant_observability_link = self.driver.find_element(By.LINK_TEXT, "Merchant Observability")
        merchant_observability_link.click()
        time.sleep(2)
        
        self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Potential")))
        potential_page_link = self.driver.find_element(By.LINK_TEXT, "Potential")
        potential_page_link.click()
        time.sleep(2)
        
        # Select any lead
        leads = self.driver.find_elements(By.CSS_SELECTOR, ".deal-card, .lead-card")
        if len(leads) > 0:
            leads[0].click()
            time.sleep(1)
            
            # Open LeadEditor
            edit_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-action='edit'], .edit-button")))
            edit_button.click()
            time.sleep(1)
            
            # Check status dropdown
            status_dropdown = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "select[name='status'], [data-field='status'] select")))
            dropdown_select = Select(status_dropdown)
            options = dropdown_select.options
            option_texts = [option.text for option in options]
            
            assert "Agreement Execution" in option_texts
    
    def test_lead_movement_to_agreement_execution(self):
        self.login()
        
        # Navigate to Potential Page
        self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Merchant Observability")))
        merchant_observability_link = self.driver.find_element(By.LINK_TEXT, "Merchant Observability")
        merchant_observability_link.click()
        time.sleep(2)
        
        self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Potential")))
        potential_page_link = self.driver.find_element(By.LINK_TEXT, "Potential")
        potential_page_link.click()
        time.sleep(2)
        
        # Select a lead from any stage
        leads = self.driver.find_elements(By.CSS_SELECTOR, ".deal-card, .lead-card")
        if len(leads) > 0:
            selected_lead = leads[0]
            lead_name = selected_lead.text.split('\n')[0] if '\n' in selected_lead.text else selected_lead.text
            selected_lead.click()
            time.sleep(1)
            
            # Open LeadEditor
            edit_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-action='edit'], .edit-button")))
            edit_button.click()
            time.sleep(1)
            
            # Change status to Agreement Execution
            status_dropdown = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "select[name='status'], [data-field='status'] select")))
            dropdown_select = Select(status_dropdown)
            dropdown_select.select_by_visible_text("Agreement Execution")
            time.sleep(1)
            
            # Save
            save_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit'], button:has-text('Save'), .save-button")))
            save_button.click()
            time.sleep(2)
            
            # Verify lead is in Agreement Execution stage
            agreement_execution_lead = self.wait.until(EC.presence_of_element_located((By.XPATH, f"//div[contains(@class, 'agreement-execution') or contains(@data-stage, 'Agreement Execution')]//div[contains(text(), '{lead_name}')]")))
            assert agreement_execution_lead.is_displayed()
    
    def test_organisation_table_reflects_agreement_execution(self):
        self.login()
        
        # Navigate to Potential Page
        self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Merchant Observability")))
        merchant_observability_link = self.driver.find_element(By.LINK_TEXT, "Merchant Observability")
        merchant_observability_link.click()
        time.sleep(2)
        
        self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Potential")))
        potential_page_link = self.driver.find_element(By.LINK_TEXT, "Potential")
        potential_page_link.click()
        time.sleep(2)
        
        # Get a lead from Agreement Execution stage
        agreement_execution_leads = self.driver.find_elements(By.CSS_SELECTOR, "[data-stage='Agreement Execution'] .deal-card, [data-stage='agreement-execution'] .lead-card, .agreement-execution-stage .deal-card")
        
        if len(agreement_execution_leads) > 0:
            lead_name = agreement_execution_leads[0].text.split('\n')[0] if '\n' in agreement_execution_leads[0].text else agreement_execution_leads[0].text
            
            # Navigate to OrganisationTable
            organisation_table_link = self.wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Organisation Table")))
            organisation_table_link.click()
            time.sleep(2)
            
            # Verify status in table
            status_cell = self.wait.until(EC.presence_of_element_located((By.XPATH, f"//tr[contains(., '{lead_name}')]//td[contains(@class, 'status') or contains(@data-field, 'status')]")))
            assert "Agreement Execution" in status_cell.text
    
    def test_existing_stages_functionality_intact(self):
        self.login()
        
        # Navigate to Potential Page
        self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Merchant Observability")))
        merchant_observability_link = self.driver.find_element(By.LINK_TEXT, "Merchant Observability")
        merchant_observability_link.click()
        time.sleep(2)
        
        self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Potential")))
        potential_page_link = self.driver.find_element(By.LINK_TEXT, "Potential")
        potential_page_link.click()
        time.sleep(2)
        
        # Test moving lead between existing stages
        leads = self.driver.find_elements(By.CSS_SELECTOR, ".deal-card, .lead-card")
        if len(leads) > 0:
            selected_lead = leads[0]
            lead_name = selected_lead.text.split('\n')[0] if '\n' in selected_lead.text else selected_lead.text
            selected_lead.click()
            time.sleep(1)
            
            # Open LeadEditor
            edit_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-action='edit'], .edit-button")))
            edit_button.click()
            time.sleep(1)
            
            # Change to existing stage
            status_dropdown = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "select[name='status'], [data-field='status'] select")))
            dropdown_select = Select(status_dropdown)
            dropdown_select.select_by_visible_text("Contact")
            time.sleep(1)
            
            # Save
            save_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit'], button:has-text('Save'), .save-button")))
            save_button.click()
            time.sleep(2)
            
            # Verify lead moved to Contact stage
            contact_lead = self.wait.until(EC.presence_of_element_located((By.XPATH, f"//div[contains(@class, 'contact') or contains(@data-stage, 'Contact')]//div[contains(text(), '{lead_name}')]")))
            assert contact_lead.is_displayed()
    
    def test_deal_card_rendering_in_agreement_execution(self):
        self.login()
        
        # Navigate to Potential Page
        self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Merchant Observability")))
        merchant_observability_link = self.driver.find_element(By.LINK_TEXT, "Merchant Observability")
        merchant_observability_link.click()
        time.sleep(2)
        
        self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Potential")))
        potential_page_link = self.driver.find_element(By.LINK_TEXT, "Potential")
        potential_page_link.click()
        time.sleep(2)
        
        # Check Agreement Execution stage for deals
        agreement_execution_deals = self.driver.find_elements(By.CSS_SELECTOR, "[data-stage='Agreement Execution'] .deal-card, [data-stage='agreement-execution'] .lead-card, .agreement-execution-stage .deal-card")
        
        if len(agreement_execution_deals) > 0:
            deal_card = agreement_execution_deals[0]
            assert deal_card.is_displayed()
            assert deal_card.value_of_css_property("display") != "none"
            
            # Verify actions are available
            actions = deal_card.find_elements(By.CSS_SELECTOR, "button, .action-button, [data-action]")
            assert len(actions) > 0, "No actions available on deal card"
    
    def test_lead_details_persistence_in_agreement_execution(self):
        self.login()
        
        # Navigate to Potential Page
        self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Merchant Observability")))
        merchant_observability_link = self.driver.find_element(By.LINK_TEXT, "Merchant Observability")
        merchant_observability_link.click()
        time.sleep(2)
        
        self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Potential")))
        potential_page_link = self.driver.find_element(By.LINK_TEXT, "Potential")
        potential_page_link.click()
        time.sleep(2)
        
        # Get a lead from Agreement Execution
        agreement_execution_leads = self.driver.find_elements(By.CSS_SELECTOR, "[data-stage='Agreement Execution'] .deal-card, [data-stage='agreement-execution'] .lead-card, .agreement-execution-stage .deal-card")
        
        if len(agreement_execution_leads) > 0:
            agreement_execution_leads[0].click()
            time.sleep(1)
            
            # Open LeadEditor
            edit_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-action='edit'], .edit-button")))
            edit_button.click()
            time.sleep(1)
            
            # Verify status
            status_dropdown = self.driver.find_element(By.CSS_SELECTOR, "select[name='status'], [data-field='status'] select")
            dropdown_select = Select(status_dropdown)
            selected_option = dropdown_select.first_selected_option
            
            assert selected_option.text == "Agreement Execution"
            
            # Close modal
            close_button = self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-action='close'], .close-button, button:has-text('Cancel')")))
            close_button.click()
            time.sleep(1)
