import markdown
import argparse
import os

def convert_markdown_to_html(input_file, output_file=None):
    if not os.path.exists(input_file):
        print(f"Error: File '{input_file}' not found.")
        return

    with open(input_file, 'r', encoding='utf-8') as f:
        text = f.read()
    
    html = markdown.markdown(text)
    
    if output_file is None:
        output_file = os.path.splitext(input_file)[0] + '.html'
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"Successfully converted '{input_file}' to '{output_file}'")

def main():
    parser = argparse.ArgumentParser(description="Convert Markdown files to HTML.")
    parser.add_argument("input", help="Path to the input Markdown file")
    parser.add_argument("-o", "--output", help="Path to the output HTML file (optional)")
    
    args = parser.parse_args()
    convert_markdown_to_html(args.input, args.output)

if __name__ == "__main__":
    main()
