from textnode import TextNode, TextType  # noqa: I001
def main():

    dummy = TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev")

    print(dummy.__repr__())






if __name__ == "__main__":
    main()