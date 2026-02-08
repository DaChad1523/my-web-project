import os
import shutil
import sys

from src.copystatic import copy_files_recursive
from src.markdown_blocks import markdown_to_html_node
from src.extractors import extract_title

DIR_STATIC = "static"
DIR_PUBLIC = "docs"   # GitHub Pages requires docs/


def generate_single_page(md_path, template_path, dest_html_path, basepath):
    with open(md_path, "r") as f:
        markdown = f.read()

    html_node = markdown_to_html_node(markdown)
    content_html = html_node.to_html()
    title = extract_title(markdown)

    with open(template_path, "r") as f:
        template = f.read()

    full_html = template.replace("{{ Title }}", title)
    full_html = full_html.replace("{{ Content }}", content_html)

    # Rewrite links for GitHub Pages
    full_html = full_html.replace('href="/', f'href="{basepath}')
    full_html = full_html.replace('src="/', f'src="{basepath}')

    os.makedirs(os.path.dirname(dest_html_path), exist_ok=True)

    with open(dest_html_path, "w") as f:
        f.write(full_html)

    print(f"Generated page from {md_path} → {dest_html_path}")


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for entry in os.listdir(dir_path_content):
        src_path = os.path.join(dir_path_content, entry)
        dst_path = os.path.join(dest_dir_path, entry)

        if os.path.isdir(src_path):
            generate_pages_recursive(src_path, template_path, dst_path, basepath)

        elif entry.endswith(".md"):
            html_path = dst_path.replace(".md", ".html")
            generate_single_page(src_path, template_path, html_path, basepath)


def main():
    # Read basepath from CLI
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = "/"

    print("Deleting docs directory...")
    if os.path.exists(DIR_PUBLIC):
        shutil.rmtree(DIR_PUBLIC)

    print("Copying static files to docs directory...")
    copy_files_recursive(DIR_STATIC, DIR_PUBLIC)

    generate_pages_recursive("content", "template.html", DIR_PUBLIC, basepath)


if __name__ == "__main__":
    main()



