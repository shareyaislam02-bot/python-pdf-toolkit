# 📄 Python PDF Toolkit

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![pypdf](https://img.shields.io/badge/pypdf-PDF%20Processing-red?style=for-the-badge)

Merge, split, extract text, select pages, rotate, and inspect PDFs from the command line.

## ✨ What It Can Do

| Command | What it does |
| --- | --- |
| `merge` | 🔗 Combine multiple PDFs into one |
| `split` | ✂️ Split a PDF into one file per page |
| `extract` | 📝 Extract all text to a `.txt` file, page by page |
| `pages` | 📑 Extract selected pages, e.g. `1-3,5` |
| `rotate` | 🔄 Rotate every page by 90°, 180°, or 270° |
| `info` | ℹ️ Show page count and metadata (title, author, creator...) |

## 🚀 Usage

```bash
git clone https://github.com/shareyaislam02-bot/python-pdf-toolkit.git
cd python-pdf-toolkit
pip install pypdf

python pdf_toolkit.py merge merged.pdf a.pdf b.pdf c.pdf
python pdf_toolkit.py split input.pdf ./pages
python pdf_toolkit.py extract input.pdf output.txt
python pdf_toolkit.py pages input.pdf 1-3,5 selected.pdf
python pdf_toolkit.py rotate input.pdf rotated.pdf --angle 90
python pdf_toolkit.py info input.pdf
```

## 👩‍💻 Author

**Shareya Islam — DEVELOPER** • Freelancer

- 🐙 GitHub ID: [shareyaislam02-bot](https://github.com/shareyaislam02-bot)
- 📧 Email: [shareyaislam02@gmail.com](mailto:shareyaislam02@gmail.com)
- 🌐 Portfolio: https://shareyaislam02-bot.github.io/

Need custom PDF automation? Send me a message! 🚀

## 📄 License

MIT
