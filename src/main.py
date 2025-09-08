import shutil
import os

from markdown_blocks import extract_title, markdown_to_html_node

def main():
    public_dir = "./public/"
    static_dir = "./static/"

    if os.path.exists(public_dir):
        shutil.rmtree(public_dir)
    copyFiles(static_dir, public_dir)


    generate_page_recursive("./content/", "template.html", "./public/")

    # generate_page("./content/index.md", "template.html", "./public/index.html")
    # generate_page("./content/blog/glorfindel/index.md", "template.html", "./public/blog/glorfindel/index.html")
    # generate_page("./content/contact/index.md", "template.html", "./public/contact/index.html")
    # generate_page("./content/blog/majesty/index.md", "template.html", "./public/blog/majesty/index.html")
    # generate_page("./content/blog/tom/index.md", "template.html", "./public/blog/tom/index.html")


def copyFiles(source, dest):

    os.makedirs(dest, exist_ok=True)

    for dir in os.listdir(source):
        src_path = os.path.join(source, dir)
        dest_path = os.path.join(dest, dir)

        if (os.path.isfile(src_path)):
            shutil.copy(src_path, dest_path)
        else:
            copyFiles(src_path, dest_path)

def generate_page_recursive(dir_path_content, template_path, dest_dir_path):
    for dir in os.listdir(dir_path_content):
        src_path = os.path.join(dir_path_content, dir)
        dest_path = os.path.join(dest_dir_path, dir.replace(".md", ".html"))

        if (os.path.isfile(src_path)):
            generate_page(src_path, template_path, dest_path)
        else:
            generate_page_recursive(src_path, template_path, dest_path)






def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    # Lire le markdown
    with open(from_path, "r", encoding="utf-8") as f:
        from_file = f.read()

    # Lire le template
    with open(template_path, "r", encoding="utf-8") as f:
        template_file = f.read()

    html_node = markdown_to_html_node(from_file)
    html_string = html_node.to_html()
    title = extract_title(from_file)

    template_file = template_file.replace("{{ Title }}", title)
    template_file = template_file.replace("{{ Content }}", html_string)

    os.makedirs(os.path.dirname(dest_path), exist_ok=True)

    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(template_file)
    
if __name__ == "__main__":
    main()
