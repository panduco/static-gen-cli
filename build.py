import argparse
import os
import shutil
from jinja2 import Environment, FileSystemLoader
import markdown

CONTENT_DIR = "content"
DIST_DIR = "dist"
TEMPLATE_FILE = "template.html"

def build_site():
    print("🚧 Building site...")

    # 1. Setup Jinja2 Environment (Loads templates from current dir)
    env = Environment(loader=FileSystemLoader('.'))
    template = env.get_template(TEMPLATE_FILE)

    # 2. Clean/Create Dist Folder
    if os.path.exists(DIST_DIR):
        shutil.rmtree(DIST_DIR)
    os.makedirs(DIST_DIR)

    # 3. Process Markdown Files
    for filename in os.listdir(CONTENT_DIR):
        if filename.endswith(".md"):
            path = os.path.join(CONTENT_DIR, filename)
            
            with open(path, 'r') as f:
                md_text = f.read()
                
                # Convert Markdown to HTML
                html_content = markdown.markdown(md_text)
                
                # Extract title (first line usually, or default)
                lines = md_text.split('\n')
                title = lines[0].replace('#', '').strip() if lines else "Untitled"

            # Render Template with Data
            output_html = template.render(title=title, content=html_content)

            # Create Output Filename (index.md -> index.html)
            output_filename = filename.replace('.md', '.html')
            output_path = os.path.join(DIST_DIR, output_filename)

            with open(output_path, 'w') as f:
                f.write(output_html)
            
            print(f"✅ Converted: {filename} -> {output_filename}")

    print(f"\n🎉 Site built successfully! Open 'dist/index.html' to view.")

def serve_site():
    """Starts a simple local server."""
    import http.server
    import socketserver
    
    if not os.path.exists(DIST_DIR):
        print("Error: 'dist' folder not found. Run build first.")
        return

    PORT = 8000
    os.chdir(DIST_DIR) # Change directory to serve files from dist
    
    handler = http.server.SimpleHTTPRequestHandler
    
    print(f"🌐 Serving site at http://localhost:{PORT}")
    print("Press Ctrl+C to stop.")
    
    try:
        with socketserver.TCPServer(("", PORT), handler) as httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")

def main():
    parser = argparse.ArgumentParser(description="Static Site Generator")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("build", help="Build the static site")
    subparsers.add_parser("serve", help="Serve the site locally")

    args = parser.parse_args()

    if args.command == "build":
        build_site()
    elif args.command == "serve":
        serve_site()

if __name__ == "__main__":
    main()