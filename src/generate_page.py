import os
from markdown_to_html import markdown_to_html_node
from extract_title import extract_title


def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path) as f:
        from_content = f.read()
    with open(template_path) as t:
        template_content = t.read()

    html = markdown_to_html_node(from_content).to_html()
    title = extract_title(from_content)
    page = template_content.replace("{{ Title }}", title).replace("{{ Content }}", html)
    page = page.replace('href="/', f'href="{basepath}').replace('src="/', f'src="{basepath}')
    folder = os.path.dirname(dest_path)
    os.makedirs(folder, exist_ok=True)

    with open(dest_path, "w") as d:
        d.write(page)

