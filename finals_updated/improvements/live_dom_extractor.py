#!/usr/bin/env python3
"""
Live DOM Extractor Agent
Addresses the inaccurate selector issue by extracting real selectors from rendered pages

Key Improvements:
1. Browser automation for live DOM extraction
2. Real selector discovery and validation
3. Form field enumeration with actual properties
4. Dynamic content analysis
5. Selector reliability testing
"""

import time
import json
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException

import sys
sys.path.append(str(Path(__file__).parent.parent))

from core.base_agent import LayeredAgent, AgentConfig, AgentLayer, AgentCapability, AgentMessage, MessageType

logger = logging.getLogger(__name__)


class LiveDOMExtractor(LayeredAgent):
    """
    Live DOM Extractor - Addresses Inaccurate Selector Issue

    NEW CAPABILITIES:
    - Real browser automation for DOM extraction
    - Live form field discovery with actual properties
    - Selector validation and reliability testing
    - Dynamic content analysis
    - Multi-page selector mapping
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize Live DOM Extractor"""

        agent_config = AgentConfig(
            layer=AgentLayer.INGESTION,
            dependencies=["enhanced_repository_scanner"],
            max_concurrent_tasks=2,
            timeout_seconds=600
        )

        capabilities = [
            AgentCapability(
                name="extract_live_selectors",
                description="Extract real selectors from live application",
                input_schema={
                    "type": "object",
                    "properties": {
                        "application_url": {"type": "string"},
                        "target_pages": {"type": "array"},
                        "authentication": {"type": "object"}
                    },
                    "required": ["application_url"]
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "live_dom_analysis_id": {"type": "string"},
                        "extracted_selectors": {"type": "object"},
                        "form_field_mappings": {"type": "object"},
                        "selector_reliability": {"type": "object"}
                    }
                }
            )
        ]

        super().__init__(
            agent_id="live_dom_extractor",
            agent_name="Live DOM Extractor",
            config=agent_config,
            capabilities=capabilities
        )

        self.target_pages = {
            "login": "/login",
            "dashboard": "/dashboard",
            "payment_links": "/payment-links",
            "payment_links_create": "/payment-links/create"
        }

        logger.info("🌐 Live DOM Extractor initialized")

    def process_message(self, message: AgentMessage) -> Optional[AgentMessage]:
        """Process incoming messages"""
        try:
            if message.message_type == MessageType.REQUEST:
                content = message.content

                if content.get("action") == "extract_live_selectors":
                    return self._handle_live_extraction_request(message)

        except Exception as e:
            logger.error(f"❌ Live DOM Extractor error: {e}")
            return self._create_error_response(message, str(e))

        return None

    def _handle_live_extraction_request(self, message: AgentMessage) -> AgentMessage:
        """Handle live DOM extraction request"""
        content = message.content
        payload = content.get("payload", {})

        application_url = payload.get("application_url", "https://app.hyperswitch.io")
        target_pages = payload.get("target_pages", list(self.target_pages.keys()))
        authentication = payload.get("authentication", {})

        logger.info(f"🌐 Starting live DOM extraction for: {application_url}")

        try:
            live_analysis = self._perform_live_extraction(application_url, target_pages, authentication)

            # Notify completion
            self._notify_completion(message.correlation_id, True)

            # Send to Enhanced Selector Generator
            return AgentMessage(
                id=f"live_dom_{int(datetime.now().timestamp())}",
                sender_id=self.agent_id,
                receiver_id="enhanced_selector_generator",
                message_type=MessageType.REQUEST,
                content={
                    "action": "generate_reliable_selectors",
                    "payload": {
                        "live_analysis": live_analysis,
                        "application_url": application_url
                    }
                },
                timestamp=datetime.now().isoformat(),
                correlation_id=message.correlation_id
            )

        except Exception as e:
            logger.error(f"❌ Live DOM extraction failed: {e}")
            self._notify_completion(message.correlation_id, False)
            return self._create_error_response(message, str(e))

    def _perform_live_extraction(self, application_url: str, target_pages: List[str], authentication: Dict[str, Any]) -> Dict[str, Any]:
        """Perform live DOM extraction from application"""

        live_analysis_id = f"live_dom_{int(datetime.now().timestamp())}"
        analysis_start = datetime.now()

        # Setup browser
        driver = self._setup_browser()
        page_analyses = {}

        try:
            logger.info(f"🌐 Analyzing {len(target_pages)} pages")

            for page_name in target_pages:
                try:
                    page_analysis = self._analyze_page(driver, application_url, page_name, authentication)
                    page_analyses[page_name] = page_analysis
                    logger.info(f"✅ Analyzed page: {page_name}")
                except Exception as e:
                    logger.warning(f"⚠️ Failed to analyze page {page_name}: {e}")
                    continue

            # Comprehensive form field mapping
            form_field_mappings = self._create_comprehensive_form_mappings(page_analyses)

            # Selector reliability analysis
            selector_reliability = self._analyze_selector_reliability(driver, page_analyses)

            # Cross-page element mapping
            cross_page_elements = self._map_cross_page_elements(page_analyses)

        finally:
            driver.quit()

        analysis_duration = (datetime.now() - analysis_start).total_seconds()

        live_analysis = {
            "live_dom_analysis_id": live_analysis_id,
            "application_url": application_url,
            "analysis_timestamp": datetime.now().isoformat(),
            "analysis_duration": analysis_duration,
            "pages_analyzed": len(page_analyses),
            "page_analyses": page_analyses,
            "form_field_mappings": form_field_mappings,
            "selector_reliability": selector_reliability,
            "cross_page_elements": cross_page_elements,
            "analysis_metadata": {
                "total_elements": sum(len(p.get("elements", {})) for p in page_analyses.values()),
                "total_form_fields": sum(len(p.get("form_fields", {})) for p in page_analyses.values()),
                "total_buttons": sum(len(p.get("buttons", [])) for p in page_analyses.values()),
                "total_links": sum(len(p.get("links", [])) for p in page_analyses.values())
            }
        }

        logger.info(f"✅ Live DOM extraction completed: {len(page_analyses)} pages in {analysis_duration:.2f}s")
        return live_analysis

    def _setup_browser(self) -> webdriver.Chrome:
        """Setup browser for DOM extraction"""
        options = Options()
        options.add_argument("--headless")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-extensions")
        options.add_argument("--disable-images")  # Faster loading

        driver = webdriver.Chrome(options=options)
        driver.implicitly_wait(10)
        driver.set_page_load_timeout(30)

        return driver

    def _analyze_page(self, driver: webdriver.Chrome, base_url: str, page_name: str, authentication: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze a specific page for elements and selectors"""

        page_url = base_url + self.target_pages.get(page_name, f"/{page_name}")

        # Handle authentication if needed
        if page_name != "login" and authentication:
            self._perform_authentication(driver, base_url, authentication)

        # Navigate to target page
        driver.get(page_url)

        # Wait for page to load
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )

        # Additional wait for dynamic content
        time.sleep(3)

        # Extract page elements
        page_analysis = {
            "page_name": page_name,
            "page_url": page_url,
            "page_title": driver.title,
            "elements": self._extract_all_elements(driver),
            "form_fields": self._extract_form_fields_live(driver),
            "buttons": self._extract_buttons_live(driver),
            "links": self._extract_links_live(driver),
            "modals": self._extract_modals_live(driver),
            "tables": self._extract_tables_live(driver),
            "navigation": self._extract_navigation_live(driver),
            "page_structure": self._analyze_page_structure(driver)
        }

        # Specific analysis for payment links pages
        if "payment" in page_name.lower():
            page_analysis.update(self._analyze_payment_links_specific(driver))

        return page_analysis

    def _perform_authentication(self, driver: webdriver.Chrome, base_url: str, auth_config: Dict[str, Any]) -> bool:
        """Perform authentication to access protected pages"""
        try:
            login_url = base_url + "/login"
            driver.get(login_url)

            # Find and fill email
            email_selectors = [
                "input[name='email']",
                "input[type='email']",
                "input[placeholder*='email' i]",
                "#email",
                "[data-testid*='email']"
            ]

            email_input = self._find_element_with_fallbacks(driver, email_selectors)
            if email_input:
                email_input.clear()
                email_input.send_keys(auth_config.get("email", "test@example.com"))

            # Find and fill password
            password_selectors = [
                "input[name='password']",
                "input[type='password']",
                "#password",
                "[data-testid*='password']"
            ]

            password_input = self._find_element_with_fallbacks(driver, password_selectors)
            if password_input:
                password_input.clear()
                password_input.send_keys(auth_config.get("password", "password"))

            # Find and click login button
            login_button_selectors = [
                "button[type='submit']",
                "button:contains('Sign In')",
                "button:contains('Login')",
                ".login-btn",
                "[data-testid*='login']"
            ]

            login_button = self._find_element_with_fallbacks(driver, login_button_selectors)
            if login_button:
                login_button.click()

                # Wait for dashboard or redirect
                WebDriverWait(driver, 20).until(
                    lambda d: "dashboard" in d.current_url.lower() or "home" in d.current_url.lower()
                )

                return True

        except Exception as e:
            logger.warning(f"⚠️ Authentication failed: {e}")

        return False

    def _extract_all_elements(self, driver: webdriver.Chrome) -> Dict[str, Any]:
        """Extract all significant elements from the page"""
        elements = {}

        # Find all interactive elements
        interactive_tags = ["input", "button", "select", "textarea", "a"]

        for tag in interactive_tags:
            tag_elements = driver.find_elements(By.TAG_NAME, tag)
            elements[tag] = []

            for element in tag_elements:
                try:
                    element_info = {
                        "tag": tag,
                        "id": element.get_attribute("id"),
                        "name": element.get_attribute("name"),
                        "class": element.get_attribute("class"),
                        "data_testid": element.get_attribute("data-testid"),
                        "data_cy": element.get_attribute("data-cy"),
                        "type": element.get_attribute("type"),
                        "placeholder": element.get_attribute("placeholder"),
                        "aria_label": element.get_attribute("aria-label"),
                        "text": element.text.strip()[:100] if element.text else "",
                        "visible": element.is_displayed(),
                        "enabled": element.is_enabled(),
                        "location": element.location,
                        "size": element.size
                    }

                    # Generate multiple selector options
                    element_info["selectors"] = self._generate_element_selectors(element_info)

                    elements[tag].append(element_info)

                except Exception as e:
                    logger.debug(f"Error extracting element info: {e}")
                    continue

        return elements

    def _extract_form_fields_live(self, driver: webdriver.Chrome) -> Dict[str, Any]:
        """Extract comprehensive form field information from live page"""
        form_fields = {}

        # Find all forms
        forms = driver.find_elements(By.TAG_NAME, "form")

        for form_idx, form in enumerate(forms):
            form_id = form.get_attribute("id") or f"form_{form_idx}"

            # Extract all input types
            inputs = form.find_elements(By.TAG_NAME, "input")
            selects = form.find_elements(By.TAG_NAME, "select")
            textareas = form.find_elements(By.TAG_NAME, "textarea")

            all_fields = []
            all_fields.extend([(inp, "input") for inp in inputs])
            all_fields.extend([(sel, "select") for sel in selects])
            all_fields.extend([(txt, "textarea") for txt in textareas])

            form_field_info = {}

            for field, field_type in all_fields:
                try:
                    field_name = field.get_attribute("name") or field.get_attribute("id") or f"field_{len(form_field_info)}"

                    field_info = {
                        "name": field_name,
                        "type": field.get_attribute("type") or field_type,
                        "required": field.get_attribute("required") is not None,
                        "disabled": not field.is_enabled(),
                        "placeholder": field.get_attribute("placeholder"),
                        "value": field.get_attribute("value"),
                        "min": field.get_attribute("min"),
                        "max": field.get_attribute("max"),
                        "maxlength": field.get_attribute("maxlength"),
                        "pattern": field.get_attribute("pattern"),
                        "data_testid": field.get_attribute("data-testid"),
                        "data_cy": field.get_attribute("data-cy"),
                        "css_classes": field.get_attribute("class"),
                        "aria_label": field.get_attribute("aria-label"),
                        "label": self._find_field_label(driver, field),
                        "selectors": self._generate_field_selectors(field, field_name),
                        "validation": self._extract_field_validation_live(field)
                    }

                    # Extract options for select fields
                    if field_type == "select" or field.tag_name == "select":
                        options = field.find_elements(By.TAG_NAME, "option")
                        field_info["options"] = [
                            {
                                "value": opt.get_attribute("value"),
                                "text": opt.text,
                                "selected": opt.is_selected()
                            }
                            for opt in options
                        ]

                    form_field_info[field_name] = field_info

                except Exception as e:
                    logger.debug(f"Error extracting field info: {e}")
                    continue

            if form_field_info:
                form_fields[form_id] = {
                    "form_action": form.get_attribute("action"),
                    "form_method": form.get_attribute("method"),
                    "form_id": form_id,
                    "fields": form_field_info,
                    "field_count": len(form_field_info),
                    "required_fields": [name for name, field in form_field_info.items() if field.get("required")]
                }

        return form_fields

    def _extract_buttons_live(self, driver: webdriver.Chrome) -> List[Dict[str, Any]]:
        """Extract all buttons with their properties"""
        buttons = []

        button_elements = driver.find_elements(By.TAG_NAME, "button")
        button_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='submit'], input[type='button']")

        all_buttons = button_elements + button_inputs

        for button in all_buttons:
            try:
                button_info = {
                    "tag": button.tag_name,
                    "type": button.get_attribute("type"),
                    "text": button.text.strip() or button.get_attribute("value"),
                    "id": button.get_attribute("id"),
                    "css_classes": button.get_attribute("class"),
                    "data_testid": button.get_attribute("data-testid"),
                    "data_cy": button.get_attribute("data-cy"),
                    "disabled": not button.is_enabled(),
                    "visible": button.is_displayed(),
                    "onclick": button.get_attribute("onclick"),
                    "form": button.get_attribute("form"),
                    "selectors": self._generate_button_selectors(button)
                }

                buttons.append(button_info)

            except Exception as e:
                logger.debug(f"Error extracting button info: {e}")
                continue

        return buttons

    def _extract_links_live(self, driver: webdriver.Chrome) -> List[Dict[str, Any]]:
        """Extract all navigation links"""
        links = []

        link_elements = driver.find_elements(By.TAG_NAME, "a")

        for link in link_elements:
            try:
                link_info = {
                    "href": link.get_attribute("href"),
                    "text": link.text.strip(),
                    "id": link.get_attribute("id"),
                    "css_classes": link.get_attribute("class"),
                    "data_testid": link.get_attribute("data-testid"),
                    "aria_label": link.get_attribute("aria-label"),
                    "target": link.get_attribute("target"),
                    "visible": link.is_displayed(),
                    "selectors": self._generate_link_selectors(link)
                }

                links.append(link_info)

            except Exception as e:
                logger.debug(f"Error extracting link info: {e}")
                continue

        return links

    def _extract_modals_live(self, driver: webdriver.Chrome) -> List[Dict[str, Any]]:
        """Extract modal/popup structures"""
        modals = []

        modal_selectors = [
            ".modal",
            ".dialog",
            "[role='dialog']",
            ".popup",
            ".overlay",
            "[data-testid*='modal']"
        ]

        for selector in modal_selectors:
            try:
                modal_elements = driver.find_elements(By.CSS_SELECTOR, selector)

                for modal in modal_elements:
                    if modal.is_displayed():
                        modal_info = {
                            "selector": selector,
                            "id": modal.get_attribute("id"),
                            "css_classes": modal.get_attribute("class"),
                            "data_testid": modal.get_attribute("data-testid"),
                            "role": modal.get_attribute("role"),
                            "visible": modal.is_displayed(),
                            "form_fields": self._extract_modal_form_fields(modal),
                            "buttons": self._extract_modal_buttons(modal),
                            "selectors": self._generate_modal_selectors(modal)
                        }

                        modals.append(modal_info)

            except Exception as e:
                logger.debug(f"Error extracting modal info: {e}")
                continue

        return modals

    def _extract_tables_live(self, driver: webdriver.Chrome) -> List[Dict[str, Any]]:
        """Extract table structures"""
        tables = []

        table_elements = driver.find_elements(By.TAG_NAME, "table")

        for table in table_elements:
            try:
                headers = [th.text.strip() for th in table.find_elements(By.TAG_NAME, "th")]
                rows = table.find_elements(By.TAG_NAME, "tr")

                table_info = {
                    "id": table.get_attribute("id"),
                    "css_classes": table.get_attribute("class"),
                    "data_testid": table.get_attribute("data-testid"),
                    "headers": headers,
                    "row_count": len(rows) - (1 if headers else 0),  # Subtract header row
                    "column_count": len(headers) if headers else 0,
                    "visible": table.is_displayed(),
                    "selectors": self._generate_table_selectors(table)
                }

                tables.append(table_info)

            except Exception as e:
                logger.debug(f"Error extracting table info: {e}")
                continue

        return tables

    def _extract_navigation_live(self, driver: webdriver.Chrome) -> Dict[str, Any]:
        """Extract navigation structure"""
        navigation = {
            "main_nav": [],
            "sidebar": [],
            "breadcrumbs": []
        }

        # Main navigation
        nav_elements = driver.find_elements(By.TAG_NAME, "nav")
        for nav in nav_elements:
            nav_links = nav.find_elements(By.TAG_NAME, "a")
            navigation["main_nav"].extend([
                {
                    "text": link.text.strip(),
                    "href": link.get_attribute("href"),
                    "selectors": self._generate_link_selectors(link)
                }
                for link in nav_links if link.text.strip()
            ])

        # Sidebar navigation
        sidebar_selectors = [".sidebar", ".side-nav", "[class*='sidebar']", "[data-testid*='sidebar']"]
        for selector in sidebar_selectors:
            try:
                sidebar = driver.find_element(By.CSS_SELECTOR, selector)
                sidebar_links = sidebar.find_elements(By.TAG_NAME, "a")
                navigation["sidebar"].extend([
                    {
                        "text": link.text.strip(),
                        "href": link.get_attribute("href"),
                        "selectors": self._generate_link_selectors(link)
                    }
                    for link in sidebar_links if link.text.strip()
                ])
                break
            except NoSuchElementException:
                continue

        return navigation

    def _analyze_payment_links_specific(self, driver: webdriver.Chrome) -> Dict[str, Any]:
        """Specific analysis for Payment Links pages"""
        payment_links_analysis = {}

        # Look for create payment link button
        create_button_selectors = [
            "button:contains('Create')",
            "button:contains('New')",
            "button:contains('Add')",
            "[data-testid*='create']",
            ".create-btn",
            ".add-btn"
        ]

        for selector in create_button_selectors:
            try:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                for element in elements:
                    if "payment" in element.text.lower() or "link" in element.text.lower():
                        payment_links_analysis["create_button"] = {
                            "text": element.text,
                            "selectors": self._generate_button_selectors(element)
                        }
                        break
            except Exception:
                continue

        # Look for payment links table
        try:
            tables = driver.find_elements(By.TAG_NAME, "table")
            for table in tables:
                headers = [th.text.lower() for th in table.find_elements(By.TAG_NAME, "th")]
                if any(keyword in " ".join(headers) for keyword in ["payment", "link", "amount", "status"]):
                    payment_links_analysis["payment_links_table"] = {
                        "headers": headers,
                        "selectors": self._generate_table_selectors(table)
                    }
                    break
        except Exception:
            pass

        # Trigger create modal if button found
        if "create_button" in payment_links_analysis:
            try:
                create_btn_selector = payment_links_analysis["create_button"]["selectors"]["primary"]
                create_button = driver.find_element(By.CSS_SELECTOR, create_btn_selector)

                # Click to open modal
                driver.execute_script("arguments[0].click();", create_button)
                time.sleep(2)  # Wait for modal

                # Extract modal form fields
                modal_form_fields = self._extract_form_fields_live(driver)
                if modal_form_fields:
                    payment_links_analysis["create_modal"] = modal_form_fields

                # Close modal
                close_selectors = [".modal .close", ".modal [aria-label='Close']", ".modal .btn-close"]
                for selector in close_selectors:
                    try:
                        close_btn = driver.find_element(By.CSS_SELECTOR, selector)
                        close_btn.click()
                        time.sleep(1)
                        break
                    except NoSuchElementException:
                        continue

            except Exception as e:
                logger.debug(f"Error triggering create modal: {e}")

        return payment_links_analysis

    def _analyze_page_structure(self, driver: webdriver.Chrome) -> Dict[str, Any]:
        """Analyze overall page structure"""
        structure = {}

        # Find main content areas
        main_selectors = ["main", ".main-content", ".content", "#content", "[role='main']"]
        for selector in main_selectors:
            try:
                main_element = driver.find_element(By.CSS_SELECTOR, selector)
                structure["main_content"] = {
                    "selector": selector,
                    "id": main_element.get_attribute("id"),
                    "css_classes": main_element.get_attribute("class")
                }
                break
            except NoSuchElementException:
                continue

        # Find header
        header_selectors = ["header", ".header", ".navbar", ".top-nav"]
        for selector in header_selectors:
            try:
                header_element = driver.find_element(By.CSS_SELECTOR, selector)
                structure["header"] = {
                    "selector": selector,
                    "id": header_element.get_attribute("id"),
                    "css_classes": header_element.get_attribute("class")
                }
                break
            except NoSuchElementException:
                continue

        # Find footer
        footer_selectors = ["footer", ".footer"]
        for selector in footer_selectors:
            try:
                footer_element = driver.find_element(By.CSS_SELECTOR, selector)
                structure["footer"] = {
                    "selector": selector,
                    "id": footer_element.get_attribute("id"),
                    "css_classes": footer_element.get_attribute("class")
                }
                break
            except NoSuchElementException:
                continue

        return structure

    def _generate_element_selectors(self, element_info: Dict[str, Any]) -> Dict[str, str]:
        """Generate multiple selector options for an element"""
        selectors = {}

        # Priority 1: data-testid
        if element_info.get("data_testid"):
            selectors["data_testid"] = f'[data-testid="{element_info["data_testid"]}"]'

        # Priority 2: data-cy (Cypress)
        if element_info.get("data_cy"):
            selectors["data_cy"] = f'[data-cy="{element_info["data_cy"]}"]'

        # Priority 3: ID
        if element_info.get("id"):
            selectors["id"] = f'#{element_info["id"]}'

        # Priority 4: name attribute
        if element_info.get("name"):
            selectors["name"] = f'{element_info["tag"]}[name="{element_info["name"]}"]'

        # Priority 5: CSS classes
        if element_info.get("class"):
            classes = element_info["class"].split()
            if classes:
                selectors["css_class"] = f'{element_info["tag"]}.{".".join(classes)}'

        # Priority 6: Text-based (for buttons/links)
        if element_info.get("text") and element_info["tag"] in ["button", "a"]:
            selectors["text"] = f'{element_info["tag"]}:contains("{element_info["text"][:50]}")'

        # Priority 7: Combination selectors
        if element_info.get("type") and element_info.get("name"):
            selectors["type_name"] = f'{element_info["tag"]}[type="{element_info["type"]}"][name="{element_info["name"]}"]'

        # Set primary selector (highest priority available)
        primary_order = ["data_testid", "data_cy", "id", "name", "css_class", "text", "type_name"]
        for priority in primary_order:
            if priority in selectors:
                selectors["primary"] = selectors[priority]
                break

        return selectors

    def _generate_field_selectors(self, field_element, field_name: str) -> Dict[str, str]:
        """Generate selectors specifically for form fields"""
        selectors = {}

        # Get all attributes
        attributes = {
            "id": field_element.get_attribute("id"),
            "name": field_element.get_attribute("name"),
            "type": field_element.get_attribute("type"),
            "data_testid": field_element.get_attribute("data-testid"),
            "data_cy": field_element.get_attribute("data-cy"),
            "class": field_element.get_attribute("class"),
            "placeholder": field_element.get_attribute("placeholder")
        }

        # Build selectors
        if attributes["data_testid"]:
            selectors["primary"] = f'[data-testid="{attributes["data_testid"]}"]'
        elif attributes["id"]:
            selectors["primary"] = f'#{attributes["id"]}'
        elif attributes["name"]:
            selectors["primary"] = f'input[name="{attributes["name"]}"]'
        else:
            selectors["primary"] = f'input[placeholder="{attributes["placeholder"]}"]' if attributes["placeholder"] else None

        # Add fallback selectors
        fallbacks = []
        if attributes["name"]:
            fallbacks.append(f'input[name="{attributes["name"]}"]')
        if attributes["type"] and attributes["name"]:
            fallbacks.append(f'input[type="{attributes["type"]}"][name="{attributes["name"]}"]')
        if attributes["placeholder"]:
            fallbacks.append(f'input[placeholder="{attributes["placeholder"]}"]')

        selectors["fallbacks"] = fallbacks

        return selectors

    # Helper methods for selector generation
    def _generate_button_selectors(self, button_element) -> Dict[str, str]:
        """Generate selectors for buttons"""
        selectors = {}

        text = button_element.text.strip() or button_element.get_attribute("value")
        data_testid = button_element.get_attribute("data-testid")
        id_attr = button_element.get_attribute("id")
        css_class = button_element.get_attribute("class")

        if data_testid:
            selectors["primary"] = f'[data-testid="{data_testid}"]'
        elif text:
            selectors["primary"] = f'button:contains("{text}")'
        elif id_attr:
            selectors["primary"] = f'#{id_attr}'
        else:
            selectors["primary"] = f'button.{css_class.split()[0]}' if css_class else 'button'

        return selectors

    def _generate_link_selectors(self, link_element) -> Dict[str, str]:
        """Generate selectors for links"""
        selectors = {}

        text = link_element.text.strip()
        href = link_element.get_attribute("href")
        data_testid = link_element.get_attribute("data-testid")

        if data_testid:
            selectors["primary"] = f'[data-testid="{data_testid}"]'
        elif href:
            selectors["primary"] = f'a[href*="{href.split("/")[-1]}"]'
        elif text:
            selectors["primary"] = f'a:contains("{text}")'
        else:
            selectors["primary"] = 'a'

        return selectors

    def _generate_modal_selectors(self, modal_element) -> Dict[str, str]:
        """Generate selectors for modals"""
        selectors = {}

        data_testid = modal_element.get_attribute("data-testid")
        id_attr = modal_element.get_attribute("id")
        css_class = modal_element.get_attribute("class")

        if data_testid:
            selectors["primary"] = f'[data-testid="{data_testid}"]'
        elif id_attr:
            selectors["primary"] = f'#{id_attr}'
        else:
            selectors["primary"] = f'.{css_class.split()[0]}' if css_class else '.modal'

        return selectors

    def _generate_table_selectors(self, table_element) -> Dict[str, str]:
        """Generate selectors for tables"""
        selectors = {}

        data_testid = table_element.get_attribute("data-testid")
        id_attr = table_element.get_attribute("id")
        css_class = table_element.get_attribute("class")

        if data_testid:
            selectors["primary"] = f'[data-testid="{data_testid}"]'
        elif id_attr:
            selectors["primary"] = f'#{id_attr}'
        else:
            selectors["primary"] = f'table.{css_class.split()[0]}' if css_class else 'table'

        return selectors

    # Helper methods
    def _find_element_with_fallbacks(self, driver: webdriver.Chrome, selectors: List[str], timeout: int = 5) -> Optional[Any]:
        """Find element using fallback selectors"""
        wait = WebDriverWait(driver, timeout)

        for selector in selectors:
            try:
                return wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, selector)))
            except TimeoutException:
                continue

        return None

    def _find_field_label(self, driver: webdriver.Chrome, field_element) -> Optional[str]:
        """Find label for a form field"""
        try:
            # Try to find associated label
            field_id = field_element.get_attribute("id")
            if field_id:
                try:
                    label = driver.find_element(By.CSS_SELECTOR, f'label[for="{field_id}"]')
                    return label.text.strip()
                except NoSuchElementException:
                    pass

            # Try to find parent label
            parent = field_element.find_element(By.XPATH, "..")
            if parent.tag_name.lower() == "label":
                return parent.text.strip()

        except Exception:
            pass

        return None

    def _extract_field_validation_live(self, field_element) -> Dict[str, Any]:
        """Extract validation rules from live field"""
        validation = {}

        try:
            validation["required"] = field_element.get_attribute("required") is not None
            validation["pattern"] = field_element.get_attribute("pattern")
            validation["min"] = field_element.get_attribute("min")
            validation["max"] = field_element.get_attribute("max")
            validation["maxlength"] = field_element.get_attribute("maxlength")

            # Check for custom validation classes
            css_class = field_element.get_attribute("class") or ""
            if "required" in css_class.lower():
                validation["has_required_class"] = True
            if "invalid" in css_class.lower() or "error" in css_class.lower():
                validation["has_error_class"] = True

        except Exception as e:
            logger.debug(f"Error extracting validation: {e}")

        return validation

    def _extract_modal_form_fields(self, modal_element) -> Dict[str, Any]:
        """Extract form fields from within a modal"""
        modal_fields = {}

        try:
            inputs = modal_element.find_elements(By.TAG_NAME, "input")
            selects = modal_element.find_elements(By.TAG_NAME, "select")
            textareas = modal_element.find_elements(By.TAG_NAME, "textarea")

            all_fields = inputs + selects + textareas

            for field in all_fields:
                field_name = field.get_attribute("name") or field.get_attribute("id") or f"field_{len(modal_fields)}"
                modal_fields[field_name] = {
                    "name": field_name,
                    "type": field.get_attribute("type") or field.tag_name,
                    "required": field.get_attribute("required") is not None,
                    "selectors": self._generate_field_selectors(field, field_name)
                }

        except Exception as e:
            logger.debug(f"Error extracting modal fields: {e}")

        return modal_fields

    def _extract_modal_buttons(self, modal_element) -> List[Dict[str, Any]]:
        """Extract buttons from within a modal"""
        modal_buttons = []

        try:
            buttons = modal_element.find_elements(By.TAG_NAME, "button")

            for button in buttons:
                modal_buttons.append({
                    "text": button.text.strip(),
                    "type": button.get_attribute("type"),
                    "selectors": self._generate_button_selectors(button)
                })

        except Exception as e:
            logger.debug(f"Error extracting modal buttons: {e}")

        return modal_buttons

    def _create_comprehensive_form_mappings(self, page_analyses: Dict[str, Any]) -> Dict[str, Any]:
        """Create comprehensive mappings of all form fields across pages"""
        mappings = {}

        for page_name, page_analysis in page_analyses.items():
            form_fields = page_analysis.get("form_fields", {})
            payment_links_specific = page_analysis.get("payment_links_analysis", {})

            if form_fields:
                mappings[page_name] = {
                    "forms": form_fields,
                    "payment_links_specific": payment_links_specific
                }

        return mappings

    def _analyze_selector_reliability(self, driver: webdriver.Chrome, page_analyses: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze reliability of extracted selectors"""
        reliability = {}

        for page_name, page_analysis in page_analyses.items():
            page_reliability = {}

            # Test form field selectors
            form_fields = page_analysis.get("form_fields", {})
            for form_id, form_info in form_fields.items():
                for field_name, field_info in form_info.get("fields", {}).items():
                    selectors = field_info.get("selectors", {})
                    field_reliability = self._test_selector_reliability(driver, selectors)
                    page_reliability[f"{form_id}_{field_name}"] = field_reliability

            reliability[page_name] = page_reliability

        return reliability

    def _test_selector_reliability(self, driver: webdriver.Chrome, selectors: Dict[str, str]) -> Dict[str, Any]:
        """Test reliability of selectors"""
        reliability = {}

        for selector_type, selector in selectors.items():
            try:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                reliability[selector_type] = {
                    "selector": selector,
                    "found": len(elements) > 0,
                    "unique": len(elements) == 1,
                    "count": len(elements),
                    "reliability_score": 1.0 if len(elements) == 1 else (0.5 if len(elements) > 1 else 0.0)
                }
            except Exception as e:
                reliability[selector_type] = {
                    "selector": selector,
                    "found": False,
                    "error": str(e),
                    "reliability_score": 0.0
                }

        return reliability

    def _map_cross_page_elements(self, page_analyses: Dict[str, Any]) -> Dict[str, Any]:
        """Map elements that appear across multiple pages"""
        cross_page_elements = {
            "navigation": {},
            "common_buttons": {},
            "common_forms": {}
        }

        # Find common navigation elements
        all_nav_links = {}
        for page_name, page_analysis in page_analyses.items():
            navigation = page_analysis.get("navigation", {})
            for nav_type, links in navigation.items():
                for link in links:
                    link_text = link.get("text", "")
                    if link_text:
                        if link_text not in all_nav_links:
                            all_nav_links[link_text] = []
                        all_nav_links[link_text].append({
                            "page": page_name,
                            "nav_type": nav_type,
                            "selectors": link.get("selectors", {})
                        })

        cross_page_elements["navigation"] = {
            text: pages for text, pages in all_nav_links.items() if len(pages) > 1
        }

        return cross_page_elements

    def _notify_completion(self, correlation_id: Optional[str], success: bool) -> None:
        """Notify orchestrator of task completion"""
        self.send_message(
            receiver_id="orchestrator",
            message_type=MessageType.NOTIFICATION,
            content={
                "event": "task_completed",
                "task_id": correlation_id,
                "success": success
            },
            correlation_id=correlation_id
        )

    def _create_error_response(self, original_message: AgentMessage, error_msg: str) -> AgentMessage:
        """Create error response message"""
        return AgentMessage(
            id=f"error_{int(datetime.now().timestamp())}",
            sender_id=self.agent_id,
            receiver_id=original_message.sender_id,
            message_type=MessageType.ERROR,
            content={
                "error": error_msg,
                "original_message_id": original_message.id
            },
            timestamp=datetime.now().isoformat(),
            correlation_id=original_message.correlation_id
        )