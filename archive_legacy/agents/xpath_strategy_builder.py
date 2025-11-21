"""
XPath Strategy Builder
Generates robust, ranked XPath strategies using DOM graph structure

This module solves the problem of fragile XPaths when elements lack IDs
by using parent-child relationships, structural positions, and multi-attribute combinations.
"""

from typing import Dict, List, Any, Optional, Tuple
from .dom_graph_builder import DOMGraphBuilder, DOMNode


class XPathStrategy:
    """Represents a single XPath strategy with metadata"""

    def __init__(self, xpath: str, strategy_type: str, robustness_score: int,
                 is_unique: bool = False, description: str = ""):
        self.xpath = xpath
        self.strategy_type = strategy_type
        self.robustness_score = robustness_score
        self.is_unique = is_unique
        self.description = description

    def to_dict(self) -> Dict[str, Any]:
        return {
            "xpath": self.xpath,
            "strategy_type": self.strategy_type,
            "robustness_score": self.robustness_score,
            "is_unique": self.is_unique,
            "description": self.description
        }


class XPathStrategyBuilder:
    """
    Builds multiple ranked XPath strategies for elements using DOM graph

    Strategy Types (ordered by preference):
    1. data_attribute - Uses data-testid, data-test, data-* attributes (most robust)
    2. id_based - Uses element ID (very robust if IDs don't change)
    3. id_parent_path - Uses parent with ID + structural path (robust)
    4. multi_attribute - Combines multiple attributes (moderately robust)
    5. structural_path - Uses ancestor path with positions (fragile to structure changes)
    6. relative_sibling - Uses sibling relationships (fragile)
    7. text_based - Uses text content (very fragile, breaks with i18n)
    8. type_position - Uses tag type + position (very fragile)
    """

    # Strategy scoring weights
    STRATEGY_SCORES = {
        "data_attribute": 100,
        "id_based": 95,
        "id_parent_path": 85,
        "multi_attribute": 75,
        "class_based": 65,
        "structural_path": 50,
        "relative_sibling": 40,
        "text_based": 25,
        "type_position": 15
    }

    def __init__(self, graph_builder: DOMGraphBuilder):
        """
        Initialize strategy builder with DOM graph

        Args:
            graph_builder: DOMGraphBuilder instance with parsed graph
        """
        self.graph = graph_builder

    def generate_strategies(self, node_id: str, max_strategies: int = 5) -> List[XPathStrategy]:
        """
        Generate ranked XPath strategies for a node

        Args:
            node_id: ID of target node in graph
            max_strategies: Maximum number of strategies to generate

        Returns:
            List of XPathStrategy objects, ranked by robustness
        """
        node = self.graph.get_node(node_id)
        if not node:
            return []

        strategies = []

        # Strategy 1: Data attributes (data-testid, data-test, etc.)
        data_strategies = self._generate_data_attribute_strategies(node)
        strategies.extend(data_strategies)

        # Strategy 2: ID-based
        id_strategy = self._generate_id_strategy(node)
        if id_strategy:
            strategies.append(id_strategy)

        # Strategy 3: Parent with ID + path
        parent_id_strategies = self._generate_parent_id_path_strategies(node)
        strategies.extend(parent_id_strategies)

        # Strategy 4: Multi-attribute combination
        multi_attr_strategies = self._generate_multi_attribute_strategies(node)
        strategies.extend(multi_attr_strategies)

        # Strategy 5: Class-based
        class_strategies = self._generate_class_strategies(node)
        strategies.extend(class_strategies)

        # Strategy 6: Structural path from root or nearest ID parent
        structural_strategies = self._generate_structural_path_strategies(node)
        strategies.extend(structural_strategies)

        # Strategy 7: Relative to sibling with data attribute
        sibling_strategies = self._generate_sibling_relative_strategies(node)
        strategies.extend(sibling_strategies)

        # Strategy 8: Text-based (last resort)
        text_strategies = self._generate_text_based_strategies(node)
        strategies.extend(text_strategies)

        # Strategy 9: Type + position (very last resort)
        position_strategy = self._generate_type_position_strategy(node)
        if position_strategy:
            strategies.append(position_strategy)

        # Sort by robustness score (descending)
        strategies.sort(key=lambda s: s.robustness_score, reverse=True)

        # Return top N strategies
        return strategies[:max_strategies]

    def _generate_data_attribute_strategies(self, node: DOMNode) -> List[XPathStrategy]:
        """Generate strategies using data-* attributes"""
        strategies = []

        # Priority data attributes
        priority_attrs = ['data-testid', 'data-test', 'data-button-for', 'data-input-name',
                         'data-header-text', 'data-dropdown', 'data-icon']

        for attr in priority_attrs:
            if attr in node.attributes:
                value = node.attributes[attr]
                xpath = f'//*[@{attr}="{value}"]'
                strategies.append(XPathStrategy(
                    xpath=xpath,
                    strategy_type="data_attribute",
                    robustness_score=self.STRATEGY_SCORES["data_attribute"],
                    is_unique=True,
                    description=f"Uses {attr} attribute (most robust)"
                ))

        # Other data-* attributes
        for attr, value in node.attributes.items():
            if attr.startswith('data-') and attr not in priority_attrs:
                xpath = f'//*[@{attr}="{value}"]'
                strategies.append(XPathStrategy(
                    xpath=xpath,
                    strategy_type="data_attribute",
                    robustness_score=self.STRATEGY_SCORES["data_attribute"] - 5,
                    is_unique=False,
                    description=f"Uses {attr} attribute"
                ))

        return strategies

    def _generate_id_strategy(self, node: DOMNode) -> Optional[XPathStrategy]:
        """Generate strategy using ID attribute"""
        if 'id' in node.attributes:
            id_value = node.attributes['id']
            xpath = f'//*[@id="{id_value}"]'
            return XPathStrategy(
                xpath=xpath,
                strategy_type="id_based",
                robustness_score=self.STRATEGY_SCORES["id_based"],
                is_unique=True,
                description="Uses ID attribute (very robust)"
            )
        return None

    def _generate_parent_id_path_strategies(self, node: DOMNode) -> List[XPathStrategy]:
        """Generate strategies using nearest parent with ID + path to node"""
        strategies = []

        # Find nearest ancestor with ID or data-testid
        ancestors = self.graph.get_ancestors(node.id)

        for i, ancestor in enumerate(ancestors):
            # Check for ID
            if 'id' in ancestor.attributes:
                path = self._build_path_from_ancestor(ancestor, node)
                xpath = f'//*[@id="{ancestor.attributes["id"]}"]{path}'
                # Score decreases with distance from ID parent
                score = self.STRATEGY_SCORES["id_parent_path"] - (i * 5)
                strategies.append(XPathStrategy(
                    xpath=xpath,
                    strategy_type="id_parent_path",
                    robustness_score=max(score, 50),
                    is_unique=True,
                    description=f"Uses parent ID + {i+1} level path"
                ))
                break  # Use nearest ID parent

            # Check for data-testid as alternative
            if 'data-testid' in ancestor.attributes:
                path = self._build_path_from_ancestor(ancestor, node)
                xpath = f'//*[@data-testid="{ancestor.attributes["data-testid"]}"]{path}'
                score = self.STRATEGY_SCORES["id_parent_path"] - (i * 5)
                strategies.append(XPathStrategy(
                    xpath=xpath,
                    strategy_type="id_parent_path",
                    robustness_score=max(score, 50),
                    is_unique=True,
                    description=f"Uses parent data-testid + {i+1} level path"
                ))
                break

        return strategies

    def _build_path_from_ancestor(self, ancestor: DOMNode, target: DOMNode) -> str:
        """Build XPath from ancestor to target node"""
        path_segments = []

        # Walk from target up to ancestor, collecting path segments
        current = target
        while current and current.id != ancestor.id:
            # Build segment: //tag[position]
            segment = f"/{current.tag}"

            # Add position if there are siblings of same type
            parent = self.graph.get_parent(current.id)
            if parent:
                siblings_same_tag = [
                    child for child in self.graph.get_children(parent.id)
                    if child.tag == current.tag
                ]
                if len(siblings_same_tag) > 1:
                    # Find index among siblings of same tag
                    index = next((i + 1 for i, s in enumerate(siblings_same_tag) if s.id == current.id), 1)
                    segment += f"[{index}]"

            path_segments.insert(0, segment)
            current = parent

        return ''.join(path_segments)

    def _generate_multi_attribute_strategies(self, node: DOMNode) -> List[XPathStrategy]:
        """Generate strategies combining multiple attributes"""
        strategies = []

        # Combine tag + type + other attributes
        attrs = node.attributes.copy()

        # Skip data-* and id (handled separately)
        attrs = {k: v for k, v in attrs.items() if not k.startswith('data-') and k != 'id'}

        if len(attrs) >= 2:
            # Combine multiple attributes
            attr_conditions = [f'@{k}="{v}"' for k, v in attrs.items()]
            xpath = f'//{node.tag}[{" and ".join(attr_conditions[:3])}]'  # Max 3 attributes
            strategies.append(XPathStrategy(
                xpath=xpath,
                strategy_type="multi_attribute",
                robustness_score=self.STRATEGY_SCORES["multi_attribute"],
                is_unique=False,
                description=f"Combines {len(attr_conditions[:3])} attributes"
            ))

        # Tag + type attribute (for inputs, buttons)
        if 'type' in node.attributes:
            xpath = f'//{node.tag}[@type="{node.attributes["type"]}"]'
            strategies.append(XPathStrategy(
                xpath=xpath,
                strategy_type="multi_attribute",
                robustness_score=self.STRATEGY_SCORES["multi_attribute"] - 10,
                is_unique=False,
                description="Uses tag + type attribute"
            ))

        # Tag + name attribute
        if 'name' in node.attributes:
            xpath = f'//{node.tag}[@name="{node.attributes["name"]}"]'
            strategies.append(XPathStrategy(
                xpath=xpath,
                strategy_type="multi_attribute",
                robustness_score=self.STRATEGY_SCORES["multi_attribute"] - 5,
                is_unique=False,
                description="Uses tag + name attribute"
            ))

        return strategies

    def _generate_class_strategies(self, node: DOMNode) -> List[XPathStrategy]:
        """Generate strategies using class attributes"""
        strategies = []

        if 'class' in node.attributes or 'className' in node.attributes:
            class_value = node.attributes.get('class') or node.attributes.get('className')

            # Full class match
            xpath = f'//{node.tag}[@class="{class_value}"]'
            strategies.append(XPathStrategy(
                xpath=xpath,
                strategy_type="class_based",
                robustness_score=self.STRATEGY_SCORES["class_based"],
                is_unique=False,
                description="Uses full class attribute"
            ))

            # Contains class (for multiple classes)
            if ' ' in class_value:
                primary_class = class_value.split()[0]
                xpath = f'//{node.tag}[contains(@class, "{primary_class}")]'
                strategies.append(XPathStrategy(
                    xpath=xpath,
                    strategy_type="class_based",
                    robustness_score=self.STRATEGY_SCORES["class_based"] - 10,
                    is_unique=False,
                    description="Uses primary class with contains()"
                ))

        return strategies

    def _generate_structural_path_strategies(self, node: DOMNode) -> List[XPathStrategy]:
        """Generate strategies using full structural path"""
        strategies = []

        # Build absolute path from root
        path_segments = []
        current = node

        while current:
            segment = f"/{current.tag}"

            # Add sibling index
            parent = self.graph.get_parent(current.id)
            if parent:
                siblings_same_tag = [
                    child for child in self.graph.get_children(parent.id)
                    if child.tag == current.tag
                ]
                if len(siblings_same_tag) > 1:
                    index = current.sibling_index + 1
                    segment += f"[{index}]"

            path_segments.insert(0, segment)
            current = parent

        if path_segments:
            xpath = ''.join(path_segments)
            strategies.append(XPathStrategy(
                xpath=xpath,
                strategy_type="structural_path",
                robustness_score=self.STRATEGY_SCORES["structural_path"],
                is_unique=True,
                description="Full structural path with positions"
            ))

        return strategies

    def _generate_sibling_relative_strategies(self, node: DOMNode) -> List[XPathStrategy]:
        """Generate strategies relative to siblings with identifiable attributes"""
        strategies = []

        siblings = self.graph.get_siblings(node.id)

        for sibling in siblings:
            # If sibling has data-testid or id
            if 'data-testid' in sibling.attributes:
                # following-sibling or preceding-sibling
                if sibling.sibling_index < node.sibling_index:
                    xpath = f'//*[@data-testid="{sibling.attributes["data-testid"]}"]/following-sibling::{node.tag}[{node.sibling_index - sibling.sibling_index}]'
                else:
                    xpath = f'//*[@data-testid="{sibling.attributes["data-testid"]}"]/preceding-sibling::{node.tag}[{sibling.sibling_index - node.sibling_index}]'

                strategies.append(XPathStrategy(
                    xpath=xpath,
                    strategy_type="relative_sibling",
                    robustness_score=self.STRATEGY_SCORES["relative_sibling"],
                    is_unique=False,
                    description="Relative to sibling with data-testid"
                ))

        return strategies

    def _generate_text_based_strategies(self, node: DOMNode) -> List[XPathStrategy]:
        """Generate strategies using text content (last resort)"""
        strategies = []

        # Check for placeholder, value, or other text-like attributes
        text_attrs = ['placeholder', 'value', 'title', 'aria-label']

        for attr in text_attrs:
            if attr in node.attributes:
                value = node.attributes[attr]
                # Exact match
                xpath = f'//{node.tag}[@{attr}="{value}"]'
                strategies.append(XPathStrategy(
                    xpath=xpath,
                    strategy_type="text_based",
                    robustness_score=self.STRATEGY_SCORES["text_based"],
                    is_unique=False,
                    description=f"Uses {attr} text attribute (fragile)"
                ))

                # Contains match
                xpath = f'//{node.tag}[contains(@{attr}, "{value}")]'
                strategies.append(XPathStrategy(
                    xpath=xpath,
                    strategy_type="text_based",
                    robustness_score=self.STRATEGY_SCORES["text_based"] - 5,
                    is_unique=False,
                    description=f"Uses {attr} with contains() (very fragile)"
                ))

        return strategies

    def _generate_type_position_strategy(self, node: DOMNode) -> Optional[XPathStrategy]:
        """Generate strategy using just tag type and position (very last resort)"""
        parent = self.graph.get_parent(node.id)

        if parent:
            siblings_same_tag = [
                child for child in self.graph.get_children(parent.id)
                if child.tag == node.tag
            ]

            if siblings_same_tag:
                index = next((i + 1 for i, s in enumerate(siblings_same_tag) if s.id == node.id), 1)
                xpath = f'//{node.tag}[{index}]'
                return XPathStrategy(
                    xpath=xpath,
                    strategy_type="type_position",
                    robustness_score=self.STRATEGY_SCORES["type_position"],
                    is_unique=False,
                    description="Uses tag type + position (very fragile)"
                )

        return None

    def generate_fallback_code(self, strategies: List[XPathStrategy]) -> str:
        """
        Generate Python code with intelligent fallback logic

        Returns:
            Python code string with try-except fallback pattern
        """
        if not strategies:
            return ""

        code_lines = []

        # Primary strategy
        primary = strategies[0]
        code_lines.append(f"# Strategy 1: {primary.description}")
        code_lines.append(f'xpath = "{primary.xpath}"')
        code_lines.append("element = find(xpath)")
        code_lines.append("")

        # Fallback strategies
        for i, strategy in enumerate(strategies[1:], start=2):
            code_lines.append("if not element:")
            code_lines.append(f"    # Strategy {i}: {strategy.description}")
            code_lines.append(f'    xpath = "{strategy.xpath}"')
            code_lines.append("    element = find(xpath)")
            code_lines.append("")

        # Final check
        code_lines.append("if not element:")
        code_lines.append('    raise Exception("Element not found with any strategy")')

        return '\n'.join(code_lines)
