import os
from generate_page import generate_page


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    files = os.listdir(dir_path_content)

    for entry in files:
        source_path = os.path.join(dir_path_content, entry)
        dest_path = os.path.join(dest_dir_path, entry)

        if os.path.isfile(source_path):  # noqa: SIM102
            if source_path.endswith(".md"):
                dest_path = dest_path.replace(".md", ".html")
                generate_page(source_path, template_path, dest_path, basepath)

        else:
                generate_pages_recursive(source_path, template_path, dest_path, basepath)
