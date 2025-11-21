"""
Selector Mapper - Tight Coupling between Frontend and Automation
Maps ReScript frontend selectors to Python automation framework XPath builders
"""

from typing import Dict, Any, List, Optional, Tuple
import re


class SelectorMapper:
    """
    Tightly couples frontend ReScript data attributes with
    automation framework XPath builders and component methods
    """

    def __init__(self, frontend_catalog: Dict[str, Any], automation_catalog: Dict[str, Any]):
        """
        Initialize with catalogs from both repositories

        Args:
            frontend_catalog: Frontend ReScript module/component catalog
            automation_catalog: Automation framework catalog (XPath builders, components)
        """
        self.frontend_catalog = frontend_catalog
        self.automation_catalog = automation_catalog
        self.xpath_builders = automation_catalog.get('xpath_builders', {})
        # NEW: Graph-based XPath strategies
        self.xpath_strategies = automation_catalog.get('xpath_strategies', {})

        # Common data attribute patterns in frontend
        self.data_attr_patterns = {
            'data-button-for': 'data_button_for',
            'data-button-text': 'data_button_text',
            'data-input-name': 'data_input_name',
            'data-dropdown': 'data_dropdown',
            'data-form-label': 'data_form_label',
            'data-header-text': 'data_header_text',
            'data-description-text': 'data_description_text',
            'data-toast': 'data_toast',
            'data-icon': 'data_icon',
            'data-accordion': 'data_accordion',
            'data-breadcrumb': 'data_breadcrumb',
            'data-checkbox': 'data_checkbox',
            'data-radio': 'data_radio',
            'data-date-picker': 'data_date_picker',
            'data-modal': 'data_modal',
            'data-table': 'data_table',
            'data-row': 'data_row',
            'data-cell': 'data_cell',
        }

        # Component method mappings
        self.component_mappings = {
            'button': {
                'class': 'DataButtonFor',
                'method': 'func_data_button_for',
                'xpath_builder': 'data_button_for',
                'import': 'from src.source.data_button_for import DataButtonFor'
            },
            'input': {
                'class': 'Input',
                'method': 'func_data_input_name',
                'xpath_builder': 'data_input_name',
                'import': 'from src.source.input import Input'
            },
            'dropdown': {
                'class': 'DataDropdown',
                'method': 'func_data_dropdown',
                'xpath_builder': 'data_dropdown',
                'import': 'from src.source.data_dropdown import DataDropdown'
            },
            'toast': {
                'class': 'DataToast',
                'method': 'func_data_toast',
                'xpath_builder': 'data_toast',
                'import': 'from src.source.data_toast import DataToast'
            },
            'checkbox': {
                'class': 'Checkbox',
                'method': 'func_checkbox',
                'xpath_builder': 'data_checkbox',
                'import': 'from src.source.checkbox import Checkbox'
            },
            'date_picker': {
                'class': 'DataDatePicker',
                'method': 'func_select_date',
                'xpath_builder': 'data_date_picker',
                'import': 'from src.source.data_date_picker import DataDatePicker'
            }
        }

    def find_module_in_frontend(self, module_name: str) -> Optional[Dict[str, Any]]:
        """
        Find a module in the frontend catalog

        Args:
            module_name: Module name to search for

        Returns:
            Module info dict or None
        """
        modules = self.frontend_catalog.get('modules', {})

        # Try exact match first
        if module_name in modules:
            return modules[module_name]

        # Try case-insensitive match
        for name, info in modules.items():
            if name.lower() == module_name.lower():
                return info

        # Try partial match
        for name, info in modules.items():
            if module_name.lower() in name.lower():
                return info

        return None

    def extract_selectors_from_module(self, module_name: str) -> Dict[str, List[str]]:
        """
        Extract all data attribute selectors from a frontend module

        Args:
            module_name: Name of the frontend module

        Returns:
            Dict mapping selector types to lists of values
        """
        module_info = self.find_module_in_frontend(module_name)
        if not module_info:
            return {}

        selectors = {}
        module_selectors = module_info.get('selectors', {})

        for attr_type, values in module_selectors.items():
            if attr_type in self.data_attr_patterns:
                selectors[attr_type] = values

        return selectors

    def map_action_to_component(self, action: str, description: str) -> Tuple[str, str, Dict]:
        """
        Map a test action to the appropriate automation component

        Args:
            action: Action type (click, input, select, etc.)
            description: Description of the step

        Returns:
            Tuple of (component_type, xpath_builder, component_config)
        """
        description_lower = description.lower()

        # Button actions
        if action == 'click' or 'click' in description_lower or 'button' in description_lower:
            return (
                'button',
                'data_button_for',
                self.component_mappings['button']
            )

        # Input actions
        if action == 'input' or 'enter' in description_lower or 'input' in description_lower or 'type' in description_lower:
            return (
                'input',
                'data_input_name',
                self.component_mappings['input']
            )

        # Dropdown actions
        if 'select' in description_lower or 'dropdown' in description_lower or 'choose' in description_lower:
            return (
                'dropdown',
                'data_dropdown',
                self.component_mappings['dropdown']
            )

        # Toast verification
        if 'toast' in description_lower or 'message' in description_lower or 'notification' in description_lower:
            return (
                'toast',
                'data_toast',
                self.component_mappings['toast']
            )

        # Checkbox
        if 'checkbox' in description_lower or 'check' in description_lower:
            return (
                'checkbox',
                'data_checkbox',
                self.component_mappings['checkbox']
            )

        # Date picker
        if 'date' in description_lower or 'calendar' in description_lower:
            return (
                'date_picker',
                'data_date_picker',
                self.component_mappings['date_picker']
            )

        # Default to button
        return (
            'button',
            'data_button_for',
            self.component_mappings['button']
        )

    def generate_xpath_builder_call(self, selector_type: str, selector_value: str,
                                   module_name: str = None,
                                   include_fallbacks: bool = True) -> str:
        """
        Generate XPath builder function call with graph-based fallbacks

        Args:
            selector_type: Type of selector (data-button-for, etc.)
            selector_value: Value for the selector
            module_name: Optional module name for strategy lookup
            include_fallbacks: Whether to include fallback strategies

        Returns:
            XPath builder function call as string (with fallbacks if enabled)
        """
        # Map frontend attribute to XPath builder function
        xpath_func = self.data_attr_patterns.get(selector_type)

        if not xpath_func:
            # Default to generic xpath builder
            primary_xpath = f"'//*[@{selector_type}=\"{selector_value}\"]'"
        else:
            # Generate primary function call
            if xpath_func == 'data_button_for':
                primary_xpath = f"data_button_for('{selector_value}')"
            elif xpath_func == 'data_input_name':
                primary_xpath = f"data_input_name('{selector_value}')"
            elif xpath_func == 'data_header_text':
                primary_xpath = f"data_header_text('{selector_value}')"
            elif xpath_func == 'data_dropdown':
                primary_xpath = f"data_dropdown('{selector_value}')"
            else:
                primary_xpath = f"{xpath_func}('{selector_value}')"

        # If fallbacks not requested, return primary only
        if not include_fallbacks:
            return primary_xpath

        # NEW: Get graph-based fallback strategies
        strategies = self._get_xpath_strategies(module_name, selector_value)

        if not strategies or len(strategies) <= 1:
            # No fallbacks available, return primary
            return primary_xpath

        # Generate code with fallback logic
        return self._generate_xpath_with_fallbacks(primary_xpath, strategies)

    def generate_component_method_call(
        self,
        component_type: str,
        action: str,
        selector_value: str,
        test_data: Optional[str] = None,
        module_name: str = None
    ) -> str:
        """
        Generate actual component method call with proper parameters

        Args:
            component_type: Type of component (button, input, etc.)
            action: Action to perform
            selector_value: Selector value from frontend
            test_data: Optional test data to pass
            module_name: Optional module name for XPath strategy lookup

        Returns:
            Complete component method call as code string
        """
        component_config = self.component_mappings.get(component_type)
        if not component_config:
            return f"# Unknown component type: {component_type}"

        component_class = component_config['class']
        method = component_config['method']

        # NEW: Get XPath strategies for this selector
        strategies = self._get_xpath_strategies(module_name, selector_value)

        # Generate method call based on component type
        if component_type == 'button':
            # NEW: Use graph-based XPath directly with common functions
            if strategies and len(strategies) > 0:
                # Use the best strategy (highest score)
                best_strategy = strategies[0]
                xpath_str = best_strategy.get('xpath', '')
                score = best_strategy.get('robustness_score', 0)

                # Generate simple code using find() and clk() common functions
                code = f"""# Using graph-based XPath (Score: {score})
xpath = '{xpath_str}'
wait(10, xpath)
scroll(xpath)
clk(find(xpath))"""
                return code
            else:
                # Fallback: Use direct XPath with data attribute
                xpath_str = f"//*[@data-button-for='{selector_value}']"
                code = f"""# Using data attribute XPath
xpath = '{xpath_str}'
wait(10, xpath)
scroll(xpath)
clk(find(xpath))"""
                return code

        elif component_type == 'input':
            field_data = test_data or 'test_value'

            # NEW: Use graph-based XPath directly with common functions
            if strategies and len(strategies) > 0:
                # Use the best strategy (highest score)
                best_strategy = strategies[0]
                xpath_str = best_strategy.get('xpath', '')
                score = best_strategy.get('robustness_score', 0)

                # Generate simple code using find() and send_keys()
                code = f"""# Using graph-based XPath (Score: {score})
xpath = '{xpath_str}'
wait(10, xpath)
scroll(xpath)
find(xpath).clear()
find(xpath).send_keys({field_data})"""
                return code
            else:
                # Fallback: Use direct XPath with data attribute
                xpath_str = f"//*[@data-input-name='{selector_value}']"
                code = f"""# Using data attribute XPath
xpath = '{xpath_str}'
wait(10, xpath)
scroll(xpath)
find(xpath).clear()
find(xpath).send_keys({field_data})"""
                return code

        elif component_type == 'dropdown':
            option_value = test_data or 'option_value'
            return f"""dropdown = DataDropdown(self.driver, self.wait)
dropdown.func_data_dropdown(
    dataDropdownKeyValue='{selector_value}',
    dropdownVisibility=True,
    dropdownEnability=True,
    dropdownClickability=True,
    optionToSelect={option_value}
)"""

        elif component_type == 'toast':
            return f"""toast = DataToast(self.driver, self.wait)
toast.func_data_toast(
    toastType='success',
    toastMessage='Expected success message',
    toastVisibility=True
)"""

        else:
            return f"{method}('{selector_value}')"

    def get_required_imports(self, components_used: List[str]) -> List[str]:
        """
        Get required imports based on components used

        Args:
            components_used: List of component types used in code

        Returns:
            List of import statements
        """
        imports = set()
        imports.add("from src.source.imports import *")

        for component_type in components_used:
            if component_type in self.component_mappings:
                import_stmt = self.component_mappings[component_type].get('import')
                if import_stmt:
                    imports.add(import_stmt)

        return sorted(list(imports))

    def generate_realistic_test_data(self, field_name: str) -> str:
        """
        Generate realistic test data based on field name

        Args:
            field_name: Name of the field

        Returns:
            Appropriate test data value
        """
        field_lower = field_name.lower()

        if 'email' in field_lower:
            return "f'test_{timestamp}@example.com'"
        elif 'username' in field_lower or 'user' in field_lower:
            return "f'test_user_{timestamp}'"
        elif 'password' in field_lower or 'pass' in field_lower:
            return "'Test@1234'"
        elif 'phone' in field_lower or 'mobile' in field_lower:
            return "f'98765{timestamp % 100000}'"
        elif 'name' in field_lower:
            return "f'Test Name {timestamp}'"
        elif 'amount' in field_lower or 'price' in field_lower:
            return "100.00"
        elif 'date' in field_lower:
            return "'2025-01-15'"
        elif 'quantity' in field_lower or 'qty' in field_lower:
            return "5"
        else:
            return "f'test_{timestamp}'"

    def _get_xpath_strategies(self, module_name: Optional[str], selector_value: str) -> List[Dict[str, Any]]:
        """
        Get XPath strategies for a selector from the catalog

        Args:
            module_name: Module name to search in
            selector_value: Selector value to find

        Returns:
            List of XPath strategy dictionaries
        """
        strategies = []

        # Search in xpath_strategies catalog
        for catalog_key, strategy_data in self.xpath_strategies.items():
            # Match by module and selector value
            if module_name and strategy_data.get('module') != module_name:
                continue

            # Check if this strategy matches our selector value
            if selector_value in catalog_key or selector_value == strategy_data.get('selector_name'):
                strategies = strategy_data.get('strategies', [])
                break

        return strategies

    def _generate_xpath_with_fallbacks(self, primary_xpath: str, strategies: List[Dict[str, Any]]) -> str:
        """
        Generate code with multiple XPath fallback strategies

        Args:
            primary_xpath: Primary XPath expression
            strategies: List of fallback strategy dictionaries

        Returns:
            Code string with try-except fallback pattern
        """
        # Start with primary strategy
        code_lines = []
        code_lines.append(f"# Primary XPath strategy")
        code_lines.append(f"xpath = {primary_xpath}")

        # Add fallback strategies (skip first as it's the primary)
        for i, strategy in enumerate(strategies[1:4], start=2):  # Max 3 fallbacks
            xpath_str = strategy.get('xpath', '')
            description = strategy.get('description', '')
            robustness_score = strategy.get('robustness_score', 0)

            code_lines.append(f"")
            code_lines.append(f"# Fallback {i}: {description} (Score: {robustness_score})")
            code_lines.append(f"fallback_xpath_{i} = '{xpath_str}'")

        return '\n'.join(code_lines)
