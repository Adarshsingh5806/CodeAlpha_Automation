import os
import re
import shutil
import requests

EMAIL_RE = re.compile(r"[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+")


def move_jpgs(src_dir: str, dest_dir: str):
    """Move .jpg/.jpeg files from src_dir to dest_dir. Returns list of moved filenames."""
    if not os.path.isdir(src_dir):
        raise FileNotFoundError(f"Source directory not found: {src_dir}")
    os.makedirs(dest_dir, exist_ok=True)
    moved = []
    for name in os.listdir(src_dir):
        if name.lower().endswith(('.jpg', '.jpeg')):
            src = os.path.join(src_dir, name)
            dst = os.path.join(dest_dir, name)
            shutil.move(src, dst)
            moved.append(name)
    return moved


def extract_emails(txt_path: str, out_path: str):
    """Extract emails from a text file and save them (one per line) to out_path. Returns count."""
    if not os.path.isfile(txt_path):
        raise FileNotFoundError(f"Input file not found: {txt_path}")
    with open(txt_path, 'r', encoding='utf-8', errors='ignore') as f:
        text = f.read()
    emails = EMAIL_RE.findall(text)
    unique = sorted(set(emails))
    os.makedirs(os.path.dirname(out_path) or '.', exist_ok=True)
    with open(out_path, 'w', encoding='utf-8') as out:
        for e in unique:
            out.write(e + '\n')
    return {'count': len(unique), 'out_path': out_path}


def scrape_title(url: str, out_path: str):
    """Scrape the HTML title of a webpage and save it to out_path."""
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
    except Exception as exc:
        raise RuntimeError(f"Failed to fetch {url}: {exc}")
    # simple title extraction
    m = re.search(r"<title[^>]*>(.*?)</title>", r.text, re.IGNORECASE | re.DOTALL)
    title = m.group(1).strip() if m else ''
    os.makedirs(os.path.dirname(out_path) or '.', exist_ok=True)
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(title)
    return {'title': title, 'out_path': out_path}
