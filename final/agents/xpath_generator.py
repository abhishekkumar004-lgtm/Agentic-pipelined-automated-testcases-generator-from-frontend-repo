"""
XPath Generator Agent

Analyzes ReScript frontend repository and generates comprehensive XPaths
for all UI elements (buttons, inputs, tables, headings, etc.)

Priority:
1. Use id attributes if present
2. Use data-testid/data-* attributes if present
3. Use relative paths from nearest id/data-testid
4. Fallback to semantic path with element type and text
"""

import os
import re
import json
from pathlib import Path
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict


@dataclass
class XPathMapping:
    """Represents an XPath mapping for a UI element"""
    element_type: str  # button, input, heading, table, etc.
    identifier: str  # name/label of the element
    xpath: str  # generated xpath
    xpath_type: str  # 'id', 'data-testid', 'relative', 'semantic'
    confidence: str  # 'high', 'medium', 'low'
    attributes: Dict[str, str]  # all found attributes
    file_path: str  # source file
    line_number: Optional[int] = None
    alternative_xpaths: List[str] = None  # fallback xpaths

    def __post_init__(self):
        if self.alternative_xpaths is None:
            self.alternative_xpaths = []


class XPathGenerator:
    """Generates XPaths from ReScript frontend repository"""

    def __init__(self, frontend_repo_path: str, output_dir: str):
        self.repo_path = Path(frontend_repo_path)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # ReScript/React element patterns
        self.element_patterns = {
            'button': [
                r'<Button[^>]*>',
                r'<button[^>]*>',
                r'onClick\s*=\s*\{',
            ],
            'input': [
                r'<Input[^>]*>',
                r'<input[^>]*>',
                r'<TextInput[^>]*>',
            ],
            'select': [
                r'<Select[^>]*>',
                r'<select[^>]*>',
                r'<Dropdown[^>]*>',
            ],
            'table': [
                r'<Table[^>]*>',
                r'<table[^>]*>',
                r'<LoadedTable[^>]*>',
            ],
            'heading': [
                r'<h[1-6][^>]*>',
                r'<PageHeading[^>]*>',
            ],
            'text': [
                r'<p[^>]*>',
                r'<span[^>]*>',
                r'<div[^>]*className\s*=\s*["\'].*text',
            ],
            'link': [
                r'<a[^>]*>',
                r'<Link[^>]*>',
            ],
            'checkbox': [
                r'<Checkbox[^>]*>',
                r'type\s*=\s*["\']checkbox',
            ],
            'radio': [
                r'<Radio[^>]*>',
                r'type\s*=\s*["\']radio',
            ],
            'modal': [
                r'<Modal[^>]*>',
                r'<Dialog[^>]*>',
            ],
            'tab': [
                r'<Tab[^>]*>',
                r'<Tabs[^>]*>',
            ],
            'card': [
                r'<Card[^>]*>',
            ],
            'form': [
                r'<form[^>]*>',
                r'<Form[^>]*>',
            ]
        }

        # Attribute patterns to extract
        self.attribute_patterns = {
            'id': r'id\s*=\s*["{]([^"}]+)["}]',
            'data-testid': r'data-testid\s*=\s*["{]([^"}]+)["}]',
            'data-button': r'data-button\s*=\s*["{]([^"}]+)["}]',
            'data-component': r'data-component\s*=\s*["{]([^"}]+)["}]',
            'className': r'className\s*=\s*["{]([^"}]+)["}]',
            'name': r'name\s*=\s*["{]([^"}]+)["}]',
            'placeholder': r'placeholder\s*=\s*["{]([^"}]+)["}]',
            'aria-label': r'aria-label\s*=\s*["{]([^"}]+)["}]',
            'role': r'role\s*=\s*["{]([^"}]+)["}]',
            'type': r'type\s*=\s*["{]([^"}]+)["}]',
        }

    def execute(self, module_name: str) -> Dict[str, Any]:
        """
        Generate XPaths for a specific module

        Args:
            module_name: Name of the module to analyze

        Returns:
            Dictionary containing all XPath mappings
        """
        print(f"\n{'='*80}")
        print(f"XPath Generator - Analyzing: {module_name}")
        print(f"{'='*80}\n")

        # Find module directory
        module_path = self._find_module_path(module_name)

        if not module_path:
            print(f"⚠️  Module '{module_name}' not found in repository")
            return {
                'module': module_name,
                'xpaths': [],
                'error': 'Module not found'
            }

        print(f"📁 Module path: {module_path}")

        # Extract XPaths from all .res files in module
        xpath_mappings = []
        res_files = list(module_path.rglob("*.res"))

        print(f"📄 Found {len(res_files)} ReScript files")

        for res_file in res_files:
            print(f"   Analyzing: {res_file.name}")
            mappings = self._analyze_file(res_file, module_name)
            xpath_mappings.extend(mappings)

        # Organize by element type
        organized = self._organize_xpaths(xpath_mappings)

        # Save to file
        output_file = self.output_dir / f"xpaths_{module_name.lower()}.json"
        with open(output_file, 'w') as f:
            json.dump(organized, f, indent=2)

        print(f"\n✅ Generated {len(xpath_mappings)} XPath mappings")
        print(f"💾 Saved to: {output_file}")

        return organized

    def _find_module_path(self, module_name: str) -> Optional[Path]:
        """Find the module directory in the repository"""
        # Common module locations
        search_paths = [
            self.repo_path / "src" / "screens" / module_name.lower(),
            self.repo_path / "src" / "screens" / module_name,
            self.repo_path / "src" / "components" / module_name.lower(),
            self.repo_path / "src" / "components" / module_name,
            self.repo_path / "src" / module_name.lower(),
            self.repo_path / "src" / module_name,
        ]

        for path in search_paths:
            if path.exists():
                return path

        # Try fuzzy search
        src_dir = self.repo_path / "src"
        if src_dir.exists():
            for item in src_dir.rglob("*"):
                if item.is_dir() and module_name.lower() in item.name.lower():
                    return item

        return None

    def _analyze_file(self, file_path: Path, module_name: str) -> List[XPathMapping]:
        """Analyze a single ReScript file and extract XPath mappings"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            print(f"   ⚠️  Error reading {file_path.name}: {e}")
            return []

        mappings = []
        lines = content.split('\n')

        # Track elements with IDs for relative path generation
        elements_with_ids = []

        # Analyze each line
        for line_num, line in enumerate(lines, 1):
            # Check for each element type
            for element_type, patterns in self.element_patterns.items():
                for pattern in patterns:
                    if re.search(pattern, line, re.IGNORECASE):
                        # Extract attributes from this element
                        attributes = self._extract_attributes(line, lines, line_num)

                        if attributes:
                            # Generate XPath based on attributes
                            xpath_mapping = self._generate_xpath(
                                element_type=element_type,
                                attributes=attributes,
                                file_path=str(file_path.relative_to(self.repo_path)),
                                line_number=line_num,
                                module_name=module_name,
                                elements_with_ids=elements_with_ids
                            )

                            if xpath_mapping:
                                mappings.append(xpath_mapping)

                                # Track if this element has an ID
                                if 'id' in attributes or 'data-testid' in attributes:
                                    elements_with_ids.append({
                                        'type': element_type,
                                        'id': attributes.get('id') or attributes.get('data-testid'),
                                        'line': line_num
                                    })

                        break  # Found match for this line

        return mappings

    def _extract_attributes(self, line: str, all_lines: List[str], line_num: int) -> Dict[str, str]:
        """Extract all attributes from an element (may span multiple lines)"""
        attributes = {}

        # Get context (current line + next 5 lines for multi-line elements)
        context_lines = all_lines[line_num-1:min(line_num+5, len(all_lines))]
        context = ' '.join(context_lines)

        # Extract each attribute type
        for attr_name, pattern in self.attribute_patterns.items():
            match = re.search(pattern, context, re.IGNORECASE)
            if match:
                # Clean the value (remove JSX interpolation markers)
                value = match.group(1).strip()
                value = re.sub(r'[{}"\']', '', value)
                attributes[attr_name] = value

        # Try to extract text content
        text_match = re.search(r'>([^<>{]+)<', line)
        if text_match:
            attributes['text'] = text_match.group(1).strip()

        # Extract onClick handler name for buttons
        onclick_match = re.search(r'onClick\s*=\s*\{?([a-zA-Z_][a-zA-Z0-9_]*)', line)
        if onclick_match:
            attributes['onClick'] = onclick_match.group(1)

        return attributes

    def _generate_xpath(
        self,
        element_type: str,
        attributes: Dict[str, str],
        file_path: str,
        line_number: int,
        module_name: str,
        elements_with_ids: List[Dict]
    ) -> Optional[XPathMapping]:
        """Generate XPath based on available attributes"""

        # Priority 1: Use ID attribute
        if 'id' in attributes:
            xpath = f"//*[@id='{attributes['id']}']"
            identifier = attributes.get('text') or attributes.get('aria-label') or attributes['id']

            # Alternative XPaths
            alternatives = []
            if element_type in ['button', 'input', 'select']:
                alternatives.append(f"//{element_type}[@id='{attributes['id']}']")

            return XPathMapping(
                element_type=element_type,
                identifier=identifier,
                xpath=xpath,
                xpath_type='id',
                confidence='high',
                attributes=attributes,
                file_path=file_path,
                line_number=line_number,
                alternative_xpaths=alternatives
            )

        # Priority 2: Use data-testid
        if 'data-testid' in attributes:
            xpath = f"//*[@data-testid='{attributes['data-testid']}']"
            identifier = attributes.get('text') or attributes.get('aria-label') or attributes['data-testid']

            alternatives = []
            if element_type in ['button', 'input', 'select']:
                alternatives.append(f"//{element_type}[@data-testid='{attributes['data-testid']}']")

            return XPathMapping(
                element_type=element_type,
                identifier=identifier,
                xpath=xpath,
                xpath_type='data-testid',
                confidence='high',
                attributes=attributes,
                file_path=file_path,
                line_number=line_number,
                alternative_xpaths=alternatives
            )

        # Priority 3: Use other data-* attributes
        for attr in ['data-button', 'data-component']:
            if attr in attributes:
                xpath = f"//*[@{attr}='{attributes[attr]}']"
                identifier = attributes.get('text') or attributes[attr]

                return XPathMapping(
                    element_type=element_type,
                    identifier=identifier,
                    xpath=xpath,
                    xpath_type='data-attribute',
                    confidence='high',
                    attributes=attributes,
                    file_path=file_path,
                    line_number=line_number,
                    alternative_xpaths=[]
                )

        # Priority 4: Relative path from nearest ID
        nearest_id_element = self._find_nearest_id(line_number, elements_with_ids)
        if nearest_id_element:
            base_xpath = f"//*[@id='{nearest_id_element['id']}']"

            # Build relative path based on element type and attributes
            if 'text' in attributes:
                xpath = f"{base_xpath}//{element_type}[contains(text(), '{attributes['text'][:30]}')]"
            elif 'aria-label' in attributes:
                xpath = f"{base_xpath}//{element_type}[@aria-label='{attributes['aria-label']}']"
            elif 'placeholder' in attributes:
                xpath = f"{base_xpath}//{element_type}[@placeholder='{attributes['placeholder']}']"
            elif 'name' in attributes:
                xpath = f"{base_xpath}//{element_type}[@name='{attributes['name']}']"
            else:
                xpath = f"{base_xpath}//{element_type}"

            identifier = attributes.get('text') or attributes.get('aria-label') or f"{element_type}_near_{nearest_id_element['id']}"

            return XPathMapping(
                element_type=element_type,
                identifier=identifier,
                xpath=xpath,
                xpath_type='relative',
                confidence='medium',
                attributes=attributes,
                file_path=file_path,
                line_number=line_number,
                alternative_xpaths=[]
            )

        # Priority 5: Semantic path with text/aria-label
        if 'text' in attributes:
            xpath = f"//{element_type}[contains(text(), '{attributes['text'][:30]}')]"
            identifier = attributes['text']

            alternatives = [
                f"//{element_type}[text()='{attributes['text']}']",
                f"//*[contains(text(), '{attributes['text'][:20]}')]"
            ]

            return XPathMapping(
                element_type=element_type,
                identifier=identifier,
                xpath=xpath,
                xpath_type='semantic',
                confidence='low',
                attributes=attributes,
                file_path=file_path,
                line_number=line_number,
                alternative_xpaths=alternatives
            )

        if 'aria-label' in attributes:
            xpath = f"//{element_type}[@aria-label='{attributes['aria-label']}']"
            identifier = attributes['aria-label']

            return XPathMapping(
                element_type=element_type,
                identifier=identifier,
                xpath=xpath,
                xpath_type='semantic',
                confidence='medium',
                attributes=attributes,
                file_path=file_path,
                line_number=line_number,
                alternative_xpaths=[]
            )

        # Priority 6: Use any available attribute
        for attr_name, attr_value in attributes.items():
            if attr_name not in ['className', 'onClick']:
                xpath = f"//{element_type}[@{attr_name}='{attr_value}']"

                return XPathMapping(
                    element_type=element_type,
                    identifier=f"{element_type}_{attr_name}_{attr_value[:20]}",
                    xpath=xpath,
                    xpath_type='attribute',
                    confidence='low',
                    attributes=attributes,
                    file_path=file_path,
                    line_number=line_number,
                    alternative_xpaths=[]
                )

        return None

    def _find_nearest_id(self, line_number: int, elements_with_ids: List[Dict]) -> Optional[Dict]:
        """Find the nearest element with an ID before the current line"""
        nearest = None
        min_distance = float('inf')

        for element in elements_with_ids:
            if element['line'] < line_number:
                distance = line_number - element['line']
                if distance < min_distance:
                    min_distance = distance
                    nearest = element

        return nearest

    def _organize_xpaths(self, mappings: List[XPathMapping]) -> Dict[str, Any]:
        """Organize XPath mappings by element type and confidence"""
        organized = {
            'total_elements': len(mappings),
            'by_type': {},
            'by_confidence': {
                'high': [],
                'medium': [],
                'low': []
            },
            'all_xpaths': []
        }

        for mapping in mappings:
            # Convert to dict
            mapping_dict = asdict(mapping)
            organized['all_xpaths'].append(mapping_dict)

            # Group by type
            if mapping.element_type not in organized['by_type']:
                organized['by_type'][mapping.element_type] = []
            organized['by_type'][mapping.element_type].append(mapping_dict)

            # Group by confidence
            organized['by_confidence'][mapping.confidence].append(mapping_dict)

        # Add summary stats
        organized['summary'] = {
            'total': len(mappings),
            'high_confidence': len(organized['by_confidence']['high']),
            'medium_confidence': len(organized['by_confidence']['medium']),
            'low_confidence': len(organized['by_confidence']['low']),
            'by_xpath_type': {
                'id': len([m for m in mappings if m.xpath_type == 'id']),
                'data-testid': len([m for m in mappings if m.xpath_type == 'data-testid']),
                'relative': len([m for m in mappings if m.xpath_type == 'relative']),
                'semantic': len([m for m in mappings if m.xpath_type == 'semantic']),
            }
        }

        return organized


if __name__ == "__main__":
    # Test the XPath generator
    import sys

    if len(sys.argv) < 2:
        print("Usage: python xpath_generator.py <module_name>")
        sys.exit(1)

    module = sys.argv[1]

    from final.core.config import Config
    config = Config()

    generator = XPathGenerator(
        frontend_repo_path=config.FRONTEND_REPO_PATH,
        output_dir=config.OUTPUT_DIR
    )

    result = generator.execute(module)
    print(f"\n📊 Summary:")
    print(f"   Total XPaths: {result['summary']['total']}")
    print(f"   High confidence: {result['summary']['high_confidence']}")
    print(f"   Using ID: {result['summary']['by_xpath_type']['id']}")
    print(f"   Using data-testid: {result['summary']['by_xpath_type']['data-testid']}")
