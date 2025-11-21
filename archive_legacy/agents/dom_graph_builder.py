"""
DOM Graph Builder
Parses ReScript JSX content and builds a graph structure representing DOM hierarchy
"""

import re
from typing import Dict, List, Any, Tuple, Optional
from dataclasses import dataclass, field


@dataclass
class DOMNode:
    """Represents a DOM element node"""
    id: str
    tag: str
    attributes: Dict[str, str] = field(default_factory=dict)
    text_content: str = ""
    parent_id: Optional[str] = None
    children_ids: List[str] = field(default_factory=list)
    sibling_index: int = 0
    depth: int = 0
    line_number: int = 0


class DOMGraphBuilder:
    """
    Builds a graph representation of DOM structure from ReScript JSX

    This enables:
    - Parent-child relationship tracking
    - Sibling position identification
    - Multi-level path generation
    - Robust XPath generation when elements lack IDs
    """

    def __init__(self):
        self.nodes: Dict[str, DOMNode] = {}
        self.node_counter = 0

    def build_graph(self, content: str, file_path: str = "") -> Dict[str, Any]:
        """
        Build DOM graph from ReScript file content

        Args:
            content: ReScript file content with JSX
            file_path: Path to source file (for debugging)

        Returns:
            Graph structure with nodes and metadata
        """
        self.nodes = {}
        self.node_counter = 0

        # Extract JSX blocks from ReScript
        jsx_blocks = self._extract_jsx_blocks(content)

        root_nodes = []
        for jsx_block in jsx_blocks:
            root_node = self._parse_jsx_tree(jsx_block)
            if root_node:
                root_nodes.append(root_node)

        # Build graph metadata
        graph = {
            "nodes": {node_id: self._node_to_dict(node) for node_id, node in self.nodes.items()},
            "root_nodes": root_nodes,
            "metadata": {
                "file_path": file_path,
                "total_nodes": len(self.nodes),
                "max_depth": max((node.depth for node in self.nodes.values()), default=0)
            }
        }

        return graph

    def _extract_jsx_blocks(self, content: str) -> List[str]:
        """
        Extract JSX blocks from ReScript content

        ReScript JSX is typically within <> </> or <tag> </tag>
        """
        jsx_blocks = []

        # Pattern to find JSX return statements or render functions
        # ReScript patterns: <div> ... </div>, <> ... </>, React.createElement patterns

        # Simple approach: find balanced angle brackets
        lines = content.split('\n')
        current_block = []
        bracket_depth = 0
        in_jsx = False

        for i, line in enumerate(lines):
            # Skip comments
            if '//' in line:
                line = line[:line.index('//')]

            # Count opening and closing JSX tags
            opening_tags = len(re.findall(r'<\w+[^/>]*>', line))
            closing_tags = len(re.findall(r'</\w+>', line))
            self_closing = len(re.findall(r'<\w+[^>]*/>', line))
            fragment_open = len(re.findall(r'<>', line))
            fragment_close = len(re.findall(r'</>', line))

            bracket_depth += opening_tags + fragment_open - closing_tags - fragment_close

            if bracket_depth > 0 or opening_tags > 0 or fragment_open > 0 or self_closing > 0:
                in_jsx = True
                current_block.append((i + 1, line))  # Store line number

            if in_jsx and bracket_depth == 0:
                if current_block:
                    jsx_blocks.append(current_block)
                    current_block = []
                in_jsx = False

        # Join blocks back into text
        return ['\n'.join(line for _, line in block) for block in jsx_blocks]

    def _parse_jsx_tree(self, jsx_content: str, parent_id: str = None, depth: int = 0) -> Optional[str]:
        """
        Parse JSX content into a tree of DOMNode objects

        Returns:
            Root node ID of parsed tree
        """
        # Tokenize JSX content
        tokens = self._tokenize_jsx(jsx_content)

        if not tokens:
            return None

        # Parse tokens into DOM tree
        root_id = self._parse_tokens(tokens, parent_id, depth)

        return root_id

    def _tokenize_jsx(self, jsx: str) -> List[Tuple[str, str, Dict[str, str]]]:
        """
        Tokenize JSX into elements

        Returns:
            List of (tag_type, tag_name, attributes) tuples
            tag_type: 'open', 'close', 'self_closing'
        """
        tokens = []

        # Pattern for JSX tags
        # <tag attr="value">  --> ('open', 'tag', {'attr': 'value'})
        # </tag>              --> ('close', 'tag', {})
        # <tag attr="value"/> --> ('self_closing', 'tag', {'attr': 'value'})

        # Opening tags: <div className="foo" id="bar">
        open_pattern = r'<(\w+)([^/>]*?)>'
        # Self-closing tags: <input type="text" />
        self_closing_pattern = r'<(\w+)([^/>]*?)/>'
        # Closing tags: </div>
        close_pattern = r'</(\w+)>'

        # Find all tags in order
        pos = 0
        while pos < len(jsx):
            # Try self-closing first (more specific)
            match = re.match(self_closing_pattern, jsx[pos:])
            if match:
                tag_name = match.group(1)
                attrs_str = match.group(2)
                attributes = self._parse_attributes(attrs_str)
                tokens.append(('self_closing', tag_name, attributes))
                pos += match.end()
                continue

            # Try closing tag
            match = re.match(close_pattern, jsx[pos:])
            if match:
                tag_name = match.group(1)
                tokens.append(('close', tag_name, {}))
                pos += match.end()
                continue

            # Try opening tag
            match = re.match(open_pattern, jsx[pos:])
            if match:
                tag_name = match.group(1)
                attrs_str = match.group(2)
                attributes = self._parse_attributes(attrs_str)
                tokens.append(('open', tag_name, attributes))
                pos += match.end()
                continue

            # No match, move forward
            pos += 1

        return tokens

    def _parse_attributes(self, attrs_str: str) -> Dict[str, str]:
        """
        Parse HTML/JSX attributes from string

        Examples:
            'className="foo" id="bar"' --> {'className': 'foo', 'id': 'bar'}
            'data-testid="submit-btn"' --> {'data-testid': 'submit-btn'}
        """
        attributes = {}

        # Pattern: attr="value" or attr='value' or attr={value}
        attr_pattern = r'(\w+(?:-\w+)*)=(?:"([^"]*)"|\'([^\']*)\'|\{([^}]*)\})'

        for match in re.finditer(attr_pattern, attrs_str):
            attr_name = match.group(1)
            attr_value = match.group(2) or match.group(3) or match.group(4) or ""
            attributes[attr_name] = attr_value

        return attributes

    def _parse_tokens(self, tokens: List[Tuple[str, str, Dict[str, str]]],
                      parent_id: Optional[str] = None,
                      depth: int = 0) -> Optional[str]:
        """
        Parse tokens into DOM nodes with parent-child relationships
        """
        if not tokens:
            return None

        stack = []
        current_parent = parent_id
        root_id = None
        sibling_counts = {}  # Track sibling index per parent

        for tag_type, tag_name, attributes in tokens:
            if tag_type == 'open':
                # Create new node
                node_id = self._create_node(
                    tag=tag_name,
                    attributes=attributes,
                    parent_id=current_parent,
                    depth=depth
                )

                # Track sibling index
                parent_key = current_parent or 'root'
                sibling_index = sibling_counts.get(parent_key, 0)
                self.nodes[node_id].sibling_index = sibling_index
                sibling_counts[parent_key] = sibling_index + 1

                # Add to parent's children
                if current_parent and current_parent in self.nodes:
                    self.nodes[current_parent].children_ids.append(node_id)

                if root_id is None:
                    root_id = node_id

                # Push to stack and set as current parent
                stack.append(current_parent)
                current_parent = node_id
                depth += 1

            elif tag_type == 'close':
                # Pop from stack
                if stack:
                    current_parent = stack.pop()
                    depth -= 1

            elif tag_type == 'self_closing':
                # Create node without children
                node_id = self._create_node(
                    tag=tag_name,
                    attributes=attributes,
                    parent_id=current_parent,
                    depth=depth
                )

                # Track sibling index
                parent_key = current_parent or 'root'
                sibling_index = sibling_counts.get(parent_key, 0)
                self.nodes[node_id].sibling_index = sibling_index
                sibling_counts[parent_key] = sibling_index + 1

                # Add to parent's children
                if current_parent and current_parent in self.nodes:
                    self.nodes[current_parent].children_ids.append(node_id)

                if root_id is None:
                    root_id = node_id

        return root_id

    def _create_node(self, tag: str, attributes: Dict[str, str],
                     parent_id: Optional[str], depth: int) -> str:
        """Create a new DOM node and add to graph"""
        node_id = f"node_{self.node_counter}"
        self.node_counter += 1

        node = DOMNode(
            id=node_id,
            tag=tag,
            attributes=attributes,
            parent_id=parent_id,
            depth=depth
        )

        self.nodes[node_id] = node
        return node_id

    def _node_to_dict(self, node: DOMNode) -> Dict[str, Any]:
        """Convert DOMNode to dictionary for serialization"""
        return {
            "id": node.id,
            "tag": node.tag,
            "attributes": node.attributes,
            "text_content": node.text_content,
            "parent_id": node.parent_id,
            "children_ids": node.children_ids,
            "sibling_index": node.sibling_index,
            "depth": node.depth,
            "line_number": node.line_number
        }

    def get_node(self, node_id: str) -> Optional[DOMNode]:
        """Get node by ID"""
        return self.nodes.get(node_id)

    def get_parent(self, node_id: str) -> Optional[DOMNode]:
        """Get parent node"""
        node = self.nodes.get(node_id)
        if node and node.parent_id:
            return self.nodes.get(node.parent_id)
        return None

    def get_children(self, node_id: str) -> List[DOMNode]:
        """Get children nodes"""
        node = self.nodes.get(node_id)
        if node:
            return [self.nodes[child_id] for child_id in node.children_ids if child_id in self.nodes]
        return []

    def get_siblings(self, node_id: str) -> List[DOMNode]:
        """Get sibling nodes"""
        node = self.nodes.get(node_id)
        if node and node.parent_id:
            parent = self.nodes[node.parent_id]
            return [self.nodes[child_id] for child_id in parent.children_ids
                    if child_id != node_id and child_id in self.nodes]
        return []

    def get_ancestors(self, node_id: str) -> List[DOMNode]:
        """Get all ancestor nodes up to root"""
        ancestors = []
        current = self.get_parent(node_id)
        while current:
            ancestors.append(current)
            current = self.get_parent(current.id)
        return ancestors

    def find_nodes_by_attribute(self, attr_name: str, attr_value: str = None) -> List[DOMNode]:
        """Find nodes by attribute name (and optionally value)"""
        results = []
        for node in self.nodes.values():
            if attr_name in node.attributes:
                if attr_value is None or node.attributes[attr_name] == attr_value:
                    results.append(node)
        return results

    def find_nodes_by_tag(self, tag: str) -> List[DOMNode]:
        """Find nodes by tag name"""
        return [node for node in self.nodes.values() if node.tag.lower() == tag.lower()]
