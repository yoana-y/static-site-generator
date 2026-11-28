class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children:list = children
        self.props:dict = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self) -> str:
        props:str = ""

        if self.props:
            for key in self.props:
                value = self.props[key]
                props += f' {key}="{value}"'

        return props

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"


class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.value is None:
            raise ValueError

        if not self.tag:
            return f"{self.value}"

        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"   

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag=tag, children=children, props=props)

    def to_html(self):
        if not self.tag:
            raise ValueError("Tag is required")
        if not self.children:
            raise ValueError("At least one child required")

        html_text = ""
        for child in self.children:
            html_text += child.to_html()

        return f"<{self.tag}{self.props_to_html()}>{html_text}</{self.tag}>"

