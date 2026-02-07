import unittest
from textnode import TextNode, TextType
from textnode_to_html import text_node_to_html_node
from leafnode import LeafNode

class TestTextNodeToHTML(unittest.TestCase):
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html = text_node_to_html_node(node)
        self.assertEqual(html.tag, None)
        self.assertEqual(html.value, "This is a text node")

    def test_bold(self):
        node = TextNode("Bold!", TextType.BOLD)
        html = text_node_to_html_node(node)
        self.assertEqual(html.tag, "b")
        self.assertEqual(html.value, "Bold!")

    def test_link(self):
        node = TextNode("Click", TextType.LINK, "https://example.com")
        html = text_node_to_html_node(node)
        self.assertEqual(html.tag, "a")
        self.assertEqual(html.props, {"href": "https://example.com"})

    def test_image(self):
        node = TextNode("Alt text", TextType.IMAGE, "https://img.com/pic.png")
        html = text_node_to_html_node(node)
        self.assertEqual(html.tag, "img")
        self.assertEqual(html.props, {
            "src": "https://img.com/pic.png",
            "alt": "Alt text"
        })
        self.assertEqual(html.value, "")

    def test_unknown_type(self):
        class FakeType:
            pass
        bad_node = TextNode("oops", FakeType())
        with self.assertRaises(Exception):
            text_node_to_html_node(bad_node)

if __name__ == "__main__":
    unittest.main()
