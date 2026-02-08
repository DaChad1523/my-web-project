import os
import shutil
import sys

from src.copystatic import copy_files_recursive
from src.markdown_blocks import markdown_to_html_node
from src.extractors import extract_title

DIR_STATIC = "static"
DIR_PUBLIC = "public"


def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r") as f:
        markdown = f.read()

    with open(template_path, "r") as f:
        template = f.read()

    html_node = markdown_to_html_node(markdown)
    content_html = html_node.to_html()

    title = extract_title(markdown)

    full_html = template.replace("{{ Title }}", title)
    full_html = full_html.replace("{{ Content }}", content_html)

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, "w") as f:
        f.write(full_html)


def generate_single_page(md_path, template_path, dest_html_path):
    with open(md_path, "r") as f:
        markdown = f.read()

    html_node = markdown_to_html_node(markdown)
    content_html = html_node.to_html()
    title = extract_title(markdown)

    with open(template_path, "r") as f:
        template = f.read()

    full_html = template.replace("{{ Title }}", title)
    full_html = full_html.replace("{{ Content }}", content_html)

    os.makedirs(os.path.dirname(dest_html_path), exist_ok=True)

    with open(dest_html_path, "w") as f:
        f.write(full_html)

    print(f"Generated page from {md_path} → {dest_html_path}")


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path):
    for entry in os.listdir(dir_path_content):
        src_path = os.path.join(dir_path_content, entry)
        dst_path = os.path.join(dest_dir_path, entry)

        # If it's a directory, recurse
        if os.path.isdir(src_path):
            generate_pages_recursive(src_path, template_path, dst_path)

        # If it's a markdown file, generate HTML
        elif entry.endswith(".md"):
            html_path = dst_path.replace(".md", ".html")
            generate_single_page(src_path, template_path, html_path)


def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = "/"

    print("Deleting public directory...")
    if os.path.exists(DIR_PUBLIC):
        shutil.rmtree(DIR_PUBLIC)

    print("Copying static files to public directory...")
    copy_files_recursive(DIR_STATIC, DIR_PUBLIC)

    generate_pages_recursive("content", "template.html", "public")




if __name__ == "__main__":
    main()


