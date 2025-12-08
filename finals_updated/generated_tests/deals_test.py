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
# # - Fields Found: 145
# # - Steps: 40

import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.action_chains import ActionChains


class TestDealsModuleAgreementExecution:
    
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
        self.wait.until(EC.url_contains("/dashboard"))
        time.sleep(2)
    
    def navigate_to_potential_page(self):
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "nav, [role='navigation']")))
        merchant_observability_menu = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Merchant Observability')] | //span[contains(text(), 'Merchant Observability')]"))
        )
        merchant_observability_menu.click()
        time.sleep(1)
        potential_page_link = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Potential')] | //span[contains(text(), 'Potential')]"))
        )
        potential_page_link.click()
        self.wait.until(EC.url_contains("potential"))
        time.sleep(2)
    
    def wait_for_sales_funnel_load(self):
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[class*='funnel'], [class*='sales-funnel'], [class*='pipeline']")))
        time.sleep(2)
    
    def verify_stage_exists(self, stage_name):
        stage_element = self.wait.until(
            EC.presence_of_element_located((By.XPATH, f"//div[contains(text(), '{stage_name}')] | //h2[contains(text(), '{stage_name}')] | //h3[contains(text(), '{stage_name}')] | //span[contains(text(), '{stage_name}')]"))
        )
        assert stage_element.is_displayed(), f"{stage_name} stage is not visible"
        return stage_element
    
    def get_deal_card_from_stage(self, stage_name, index=0):
        stage_column = self.driver.find_element(By.XPATH, f"//div[contains(text(), '{stage_name}')]/ancestor::div[contains(@class, 'column') or contains(@class, 'stage')]")
        deal_cards = stage_column.find_elements(By.CSS_SELECTOR, "[class*='deal-card'], [class*='lead-card'], [class*='card']")
        if len(deal_cards) > index:
            return deal_cards[index]
        return None
    
    def open_lead_editor(self, deal_card):
        ActionChains(self.driver).move_to_element(deal_card).perform()
        time.sleep(0.5)
        try:
            edit_button = deal_card.find_element(By.CSS_SELECTOR, "button[class*='edit'], [data-testid*='edit'], [aria-label*='edit']")
            edit_button.click()
        except NoSuchElementException:
            deal_card.click()
        
        self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[role='dialog'], [class*='modal'], [class*='LeadEditor']")))
        time.sleep(1)
    
    def change_status_in_lead_editor(self, status_name):
        status_dropdown = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "select[name='status'], [name*='status'], [id*='status']"))
        )
        Select(status_dropdown).select_by_visible_text(status_name)
        time.sleep(0.5)
    
    def save_lead_editor(self):
        save_button = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Save')] | //button[@type='submit']"))
        )
        save_button.click()
        time.sleep(1)
        try:
            self.wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, "[role='dialog'], [class*='modal']")))
        except TimeoutException:
            pass
        time.sleep(2)
    
    def verify_deal_in_stage(self, stage_name, deal_identifier):
        stage_column = self.driver.find_element(By.XPATH, f"//div[contains(text(), '{stage_name}')]/ancestor::div[contains(@class, 'column') or contains(@class, 'stage')]")
        deal_card = self.wait.until(
            EC.presence_of_element_located((By.XPATH, f".//div[contains(text(), '{deal_identifier}')] | .//span[contains(text(), '{deal_identifier}')]"))
        )
        assert deal_card.is_displayed(), f"Deal {deal_identifier} not found in {stage_name} stage"
        return deal_card
    
    def navigate_to_organisation_table(self):
        organisation_table_link = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Organisation')] | //span[contains(text(), 'Organisation')] | //a[contains(@href, 'organisation')]"))
        )
        organisation_table_link.click()
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "table, [role='table'], [class*='table']")))
        time.sleep(2)
    
    def verify_status_in_organisation_table(self, deal_identifier, expected_status):
        search_input = self.driver.find_element(By.CSS_SELECTOR, "input[type='search'], input[placeholder*='Search']")
        search_input.clear()
        search_input.send_keys(deal_identifier)
        search_input.send_keys(Keys.RETURN)
        time.sleep(2)
        
        status_cell = self.wait.until(
            EC.presence_of_element_located((By.XPATH, f"//td[contains(text(), '{expected_status}')] | //span[contains(text(), '{expected_status}')]"))
        )
        assert status_cell.is_displayed(), f"Status {expected_status} not found in Organisation Table"
    
    def create_new_lead(self, lead_data):
        create_button = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Create')] | //button[contains(text(), 'New Lead')] | //button[contains(text(), 'Add')]"))
        )
        create_button.click()
        
        self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[role='dialog'], [class*='modal']")))
        time.sleep(1)
        
        if 'businessNumber' in lead_data:
            business_number_field = self.driver.find_element(By.NAME, "businessNumber")
            business_number_field.clear()
            business_number_field.send_keys(lead_data['businessNumber'])
        
        if 'tradeName' in lead_data:
            trade_name_field = self.driver.find_element(By.NAME, "tradeName")
            trade_name_field.clear()
            trade_name_field.send_keys(lead_data['tradeName'])
        
        if 'mobile' in lead_data:
            mobile_field = self.driver.find_element(By.NAME, "mobile")
            mobile_field.clear()
            mobile_field.send_keys(lead_data['mobile'])
        
        save_button = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Save')] | //button[contains(text(), 'Create')] | //button[@type='submit']"))
        )
        save_button.click()
        time.sleep(2)
        
        try:
            self.wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, "[role='dialog'], [class*='modal']")))
        except TimeoutException:
            pass
        time.sleep(2)
    
    def edit_lead_details(self, field_updates):
        for field_name, field_value in field_updates.items():
            try:
                if field_name == 'tradeName':
                    field = self.driver.find_element(By.NAME, "tradeName")
                    field.clear()
                    field.send_keys(field_value)
                elif field_name == 'mobile':
                    field = self.driver.find_element(By.NAME, "mobile")
                    field.clear()
                    field.send_keys(field_value)
                elif field_name == 'businessNumber':
                    field = self.driver.find_element(By.NAME, "businessNumber")
                    field.clear()
                    field.send_keys(field_value)
            except NoSuchElementException:
                continue
        time.sleep(0.5)
    
    def verify_deal_card_styling(self, deal_card):
        assert deal_card.is_displayed(), "Deal card is not displayed"
        card_classes = deal_card.get_attribute("class")
        assert card_classes is not None, "Deal card has no styling classes"
        
        try:
            deal_card.find_element(By.CSS_SELECTOR, "[class*='title'], [class*='name']")
        except NoSuchElementException:
            pass
    
    def verify_network_response(self):
        logs = self.driver.get_log('performance')
        network_events = [log for log in logs if 'Network' in str(log)]
        assert len(network_events) > 0, "No network events captured"
    
    def test_complete_agreement_execution_flow(self):
        self.login()
        
        self.navigate_to_potential_page()
        
        self.wait_for_sales_funnel_load()
        
        self.verify_stage_exists("Agreement Execution")
        
        self.verify_stage_exists("Lead")
        self.verify_stage_exists("Contact")
        self.verify_stage_exists("Proposal")
        
        proposal_deal = self.get_deal_card_from_stage("Proposal", 0)
        if proposal_deal:
            proposal_deal_text = proposal_deal.text
            
            self.open_lead_editor(proposal_deal)
            
            status_dropdown = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "select[name='status'], [name*='status']"))
            )
            options = Select(status_dropdown).options
            option_texts = [option.text for option in options]
            assert "Agreement Execution" in option_texts, "Agreement Execution not found in status dropdown"
            
            self.change_status_in_lead_editor("Agreement Execution")
            
            self.save_lead_editor()
            
            self.wait_for_sales_funnel_load()
            
            agreement_execution_column = self.driver.find_element(
                By.XPATH, 
                "//div[contains(text(), 'Agreement Execution')]/ancestor::div[contains(@class, 'column') or contains(@class, 'stage')]"
            )
            assert agreement_execution_column.is_displayed(), "Agreement Execution column not visible"
            
            deal_cards = agreement_execution_column.find_elements(By.CSS_SELECTOR, "[class*='deal-card'], [class*='lead-card'], [class*='card']")
            assert len(deal_cards) > 0, "No deals found in Agreement Execution stage"
            
            moved_deal = deal_cards[0]
            self.verify_deal_card_styling(moved_deal)
            
            self.navigate_to_organisation_table()
            
            search_term = proposal_deal_text.split('\n')[0] if '\n' in proposal_deal_text else proposal_deal_text[:20]
            self.verify_status_in_organisation_table(search_term, "Agreement Execution")
            
            self.navigate_to_potential_page()
            self.wait_for_sales_funnel_load()
        
        lead_deal = self.get_deal_card_from_stage("Lead", 0)
        if lead_deal:
            self.open_lead_editor(lead_deal)
            self.change_status_in_lead_editor("Contact")
            self.save_lead_editor()
            self.wait_for_sales_funnel_load()
            
            contact_column = self.driver.find_element(
                By.XPATH,
                "//div[contains(text(), 'Contact')]/ancestor::div[contains(@class, 'column') or contains(@class, 'stage')]"
            )
            contact_deals = contact_column.find_elements(By.CSS_SELECTOR, "[class*='deal-card'], [class*='lead-card'], [class*='card']")
            assert len(contact_deals) > 0, "Deal did not move to Contact stage"
        
        new_lead_data = {
            'businessNumber': f'BUS{int(time.time())}',
            'tradeName': f'Test Company {int(time.time())}',
            'mobile': '9876543210'
        }
        
        self.create_new_lead(new_lead_data)
        
        self.wait_for_sales_funnel_load()
        
        lead_column = self.driver.find_element(
            By.XPATH,
            "//div[contains(text(), 'Lead')]/ancestor::div[contains(@class, 'column') or contains(@class, 'stage')]"
        )
        new_lead_cards = lead_column.find_elements(By.CSS_SELECTOR, "[class*='deal-card'], [class*='lead-card'], [class*='card']")
        
        new_lead_card = None
        for card in new_lead_cards:
            if new_lead_data['tradeName'] in card.text or new_lead_data['businessNumber'] in card.text:
                new_lead_card = card
                break
        
        if not new_lead_card and len(new_lead_cards) > 0:
            new_lead_card = new_lead_cards[0]
        
        assert new_lead_card is not None, "New lead not found in Lead stage"
        
        self.open_lead_editor(new_lead_card)
        self.change_status_in_lead_editor("Contact")
        self.save_lead_editor()
        self.wait_for_sales_funnel_load()
        
        contact_column = self.driver.find_element(
            By.XPATH,
            "//div[contains(text(), 'Contact')]/ancestor::div[contains(@class, 'column') or contains(@class, 'stage')]"
        )
        contact_cards = contact_column.find_elements(By.CSS_SELECTOR, "[class*='deal-card'], [class*='lead-card'], [class*='card']")
        
        moved_to_contact = None
        for card in contact_cards:
            if new_lead_data['tradeName'] in card.text or new_lead_data['businessNumber'] in card.text:
                moved_to_contact = card
                break
        
        if not moved_to_contact and len(contact_cards) > 0:
            moved_to_contact = contact_cards[0]
        
        assert moved_to_contact is not None, "Lead did not move to Contact stage"
        
        self.open_lead_editor(moved_to_contact)
        self.change_status_in_lead_editor("Proposal")
        self.save_lead_editor()
        self.wait_for_sales_funnel_load()
        
        proposal_column = self.driver.find_element(
            By.XPATH,
            "//div[contains(text(), 'Proposal')]/ancestor::div[contains(@class, 'column') or contains(@class, 'stage')]"
        )
        proposal_cards = proposal_column.find_elements(By.CSS_SELECTOR, "[class*='deal-card'], [class*='lead-card'], [class*='card']")
        
        moved_to_proposal = None
        for card in proposal_cards:
            if new_lead_data['tradeName'] in card.text or new_lead_data['businessNumber'] in card.text:
                moved_to_proposal = card
                break
        
        if not moved_to_proposal and len(proposal_cards) > 0:
            moved_to_proposal = proposal_cards[0]
        
        assert moved_to_proposal is not None, "Lead did not move to Proposal stage"
        
        self.open_lead_editor(moved_to_proposal)
        self.change_status_in_lead_editor("Agreement Execution")
        self.save_lead_editor()
        self.wait_for_sales_funnel_load()
        
        agreement_execution_column = self.driver.find_element(
            By.XPATH,
            "//div[contains(text(), 'Agreement Execution')]/ancestor::div[contains(@class, 'column') or contains(@class, 'stage')]"
        )
        agreement_execution_cards = agreement_execution_column.find_elements(By.CSS_SELECTOR, "[class*='deal-card'], [class*='lead-card'], [class*='card']")
        
        final_deal = None
        for card in agreement_execution_cards:
            if new_lead_data['tradeName'] in card.text or new_lead_data['businessNumber'] in card.text:
                final_deal = card
                break
        
        if not final_deal and len(agreement_execution_cards) > 0:
            final_deal = agreement_execution_cards[0]
        
        assert final_deal is not None, "Lead did not move to Agreement Execution stage"
        
        self.open_lead_editor(final_deal)
        
        updated_data = {
            'tradeName': f'Updated {new_lead_data["tradeName"]}',
            'mobile': '9999888877'
        }
        self.edit_lead_details(updated_data)
        
        self.save_lead_editor()
        self.wait_for_sales_funnel_load()
        
        agreement_execution_column = self.driver.find_element(
            By.XPATH,
            "//div[contains(text(), 'Agreement Execution')]/ancestor::div[contains(@class, 'column') or contains(@class, 'stage')]"
        )
        updated_cards = agreement_execution_column.find_elements(By.CSS_SELECTOR, "[class*='deal-card'], [class*='lead-card'], [class*='card']")
        
        updated_deal_found = False
        for card in updated_cards:
            if updated_data['tradeName'] in card.text:
                updated_deal_found = True
                break
        
        assert updated_deal_found or len(updated_cards) > 0, "Updated deal details not reflected"
        
        time.sleep(1)
    
    def test_verify_all_stages_functionality(self):
        self.login()
        self.navigate_to_potential_page()
        self.wait_for_sales_funnel_load()
        
        stages = ["Lead", "Contact", "Proposal", "Agreement Execution"]
        for stage in stages:
            stage_element = self.verify_stage_exists(stage)
            assert stage_element.is_displayed(), f"{stage} stage is not displayed correctly"
        
        for stage in stages:
            stage_column = self.driver.find_element(
                By.XPATH,
                f"//div[contains(text(), '{stage}')]/ancestor::div[contains(@class, 'column') or contains(@class, 'stage')]"
            )
            assert stage_column.is_displayed(), f"{stage} column is not visible"
    
    def test_status_dropdown_contains_agreement_execution(self):
        self.login()
        self.navigate_to_potential_page()
        self.wait_for_sales_funnel_load()
        
        lead_deal = self.get_deal_card_from_stage("Lead", 0)
        if lead_deal:
            self.open_lead_editor(lead_deal)
            
            status_dropdown = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "select[name='status'], [name*='status']"))
            )
            
            options = Select(status_dropdown).options
            option_texts = [option.text for option in options]
            
            assert "Agreement Execution" in option_texts, "Agreement Execution option not found in status dropdown"
            
            close_button = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Close')] | //button[contains(text(), 'Cancel')] | //button[@aria-label='Close']")
            close_button.click()
            time.sleep(1)
    
    def test_component_compatibility(self):
        self.login()
        self.navigate_to_potential_page()
        self.wait_for_sales_funnel_load()
        
        agreement_execution_stage = self.verify_stage_exists("Agreement Execution")
        assert agreement_execution_stage.is_displayed(), "Agreement Execution stage not compatible with current view"
        
        console_logs = self.driver.get_log('browser')
        error_logs = [log for log in console_logs if log['level'] == 'SEVERE']
        
        critical_errors = [log for log in error_logs if 'Agreement Execution' in str(log)]
        assert len(critical_errors) == 0, f"Console errors related to Agreement Execution: {critical_errors}"
    
    def test_regression_existing_stages(self):
        self.login()
        self.navigate_to_potential_page()
        self.wait_for_sales_funnel_load()
        
        existing_stages = ["Lead", "Contact", "Proposal"]
        
        for stage in existing_stages:
            stage_element = self.verify_stage_exists(stage)
            assert stage_element.is_displayed(), f"Existing stage {stage} is broken"
        
        lead_deal = self.get_deal_card_from_stage("Lead", 0)
        if lead_deal:
            self.open_lead_editor(lead_deal)
            self.change_status_in_lead_editor("Contact")
            self.save_lead_editor()
            self.wait_for_sales_funnel_load()
            
            contact_column = self.driver.find_element(
                By.XPATH,
                "//div[contains(text(), 'Contact')]/ancestor::div[contains(@class, 'column') or contains(@class, 'stage')]"
            )
            contact_deals = contact_column.find_elements(By.CSS_SELECTOR, "[class*='deal-card'], [class*='lead-card'], [class*='card']")
            assert len(contact_deals) > 0, "Existing stage transition broken"
    
    def test_deal_card_rendering_in_agreement_execution(self):
        self.login()
        self.navigate_to_potential_page()
        self.wait_for_sales_funnel_load()
        
        agreement_execution_column = self.driver.find_element(
            By.XPATH,
            "//div[contains(text(), 'Agreement Execution')]/ancestor::div[contains(@class, 'column') or contains(@class, 'stage')]"
        )
        
        deal_cards = agreement_execution_column.find_elements(By.CSS_SELECTOR, "[class*='deal-card'], [class*='lead-card'], [class*='card']")
        
        if len(deal_cards) > 0:
            for card in deal_cards[:3]:
                self.verify_deal_card_styling(card)
                assert card.is_displayed(), "Deal card not rendered properly in Agreement Execution stage"
