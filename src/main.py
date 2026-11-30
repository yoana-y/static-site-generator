import os
import shutil
from generate_page import generate_page
from generate_pages_recursive import generate_pages_recursive
import sys


def copy_directory(source, destination):
    if not os.path.exists(destination):
        os.mkdir(destination)

    for name in os.listdir(source):
        source_path = os.path.join(source, name)
        destination_path = os.path.join(destination, name)

        if os.path.isfile(source_path):
            print(f"Copying: {source_path} -> {destination_path}")
            shutil.copy(source_path, destination_path)

        else:
            copy_directory(source_path, destination_path)

def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = "/"
    dest = "docs"

    if os.path.exists(dest):
        shutil.rmtree(dest)
    copy_directory("static", dest)

    generate_pages_recursive("content", "template.html", dest, basepath)
    
if __name__ == "__main__":
    main()