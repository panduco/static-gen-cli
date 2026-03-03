# 🏗️ Static Site Generator CLI

A simple, powerful static site generator that converts Markdown files into HTML websites using Jinja2 templates.

![Python](https://img.shields.io/badge/Python-3.6%2B-blue) ![License](https://img.shields.io/badge/License-MIT-yellow)

## ✨ Features

- **Markdown Support:** Write content in simple Markdown.
- **Templating:** Uses Jinja2 to wrap content in a consistent HTML layout.
- **Live Server:** Built-in command to serve the site locally for testing.
- **Fast Build:** Instantly generates the `dist/` folder.

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/static-gen-cli.git
   cd static-gen-cli
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

### 1. Create Content
Add `.md` files to the `content/` directory.

```markdown
# My First Post
This is written in **Markdown**.
```

### 2. Build Site
```bash
python build.py build
```
This generates HTML files in the `dist/` folder.

### 3. Preview Site
```bash
python build.py serve
```
Visit `http://localhost:8000` to see your site.

## 📂 Project Structure

```
static-gen-cli/
├── content/        # Your markdown files
├── dist/           # Generated HTML output
├── template.html   # The HTML wrapper
└── build.py        # The generator script
```

## 🔧 Customization

Edit `template.html` to change the site layout, add CSS links, or navigation bars. The `{{ content }}` variable marks where your Markdown will be inserted.

## 📜 License

This project is licensed under the MIT License.