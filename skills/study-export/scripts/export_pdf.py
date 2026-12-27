#!/usr/bin/env python3
"""Export a filled study-guide HTML file to PDF and check the result.

Usage: python3 export_pdf.py study-guide.html "Study Guide.pdf" [--preview]

Tries Playwright, then a Chrome/Chromium binary, then WeasyPrint.
Exits 1 if no PDF could be made; warnings are printed but exit 0.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def find_chrome():
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"):
        if shutil.which(name):
            return shutil.which(name)
    mac = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    return str(mac) if mac.exists() else None


def render_playwright(src, out):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception:
            exe = find_chrome()
            if not exe:
                raise
            browser = p.chromium.launch(executable_path=exe)
        page = browser.new_page()
        page.goto(src.as_uri(), wait_until="load")
        page.pdf(path=str(out), prefer_css_page_size=True, print_background=True)
        browser.close()


def render_chrome(src, out):
    exe = find_chrome()
    if not exe:
        raise RuntimeError("no Chrome or Chromium found")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
        subprocess.run([exe, "--headless=new", "--disable-gpu", "--no-sandbox",
                        f"--user-data-dir={profile}", "--no-pdf-header-footer",
                        f"--print-to-pdf={out}", src.as_uri()],
                       check=True, capture_output=True, timeout=120)


def render_weasyprint(src, out):
    from weasyprint import HTML
    HTML(filename=str(src)).write_pdf(str(out))


def check_html(html):
    body = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    warnings = []
    left = sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", body)))
    if left:
        warnings.append("Unfilled placeholders: " + ", ".join(left))
    if re.search(r"<(script|img|link|iframe)\b[^>]*(src|href)\s*=\s*[\"']?(https?:)?//", body, re.I):
        warnings.append("Remote resource found: it may render blank. Inline it instead.")
    if re.search(r"class=[\"']mermaid", body, re.I):
        warnings.append("Mermaid found: it usually renders blank. Use inline SVG.")
    return warnings


def check_pdf(out):
    try:
        from pypdf import PdfReader
    except ImportError:
        return ["pypdf isn't installed, so pages weren't checked. Look at the PDF yourself."]
    pages = PdfReader(str(out)).pages
    print(f"Pages: {len(pages)}")
    warnings = [f"Page {i} looks nearly empty." for i, p in enumerate(pages, 1)
                if len((p.extract_text() or "").strip()) < 20]
    if len(pages) > 6:
        warnings.append(f"{len(pages)} pages is long; aim for 2 to 4 before the answer key.")
    return warnings


def make_previews(out):
    if not shutil.which("pdftoppm"):
        return ["pdftoppm isn't installed, so there are no previews. Open the PDF to check it."]
    folder = out.with_name(out.stem + "-preview")
    folder.mkdir(exist_ok=True)
    for old in folder.glob("page-*.png"):  # stale pages from an earlier, longer export
        old.unlink()
    subprocess.run(["pdftoppm", "-png", "-r", "80", str(out), str(folder / "page")], check=True)
    print("Previews:", *sorted(folder.glob("page-*.png")), sep="\n  ")
    return []


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html")
    ap.add_argument("pdf")
    ap.add_argument("--preview", action="store_true", help="save a PNG of each page")
    args = ap.parse_args()

    src, out = Path(args.html).resolve(), Path(args.pdf).resolve()
    if not src.exists():
        print(f"Not found: {src}", file=sys.stderr)
        return 1
    warnings = check_html(src.read_text(encoding="utf-8"))

    with tempfile.TemporaryDirectory() as tmp:
        made = Path(tmp) / "guide.pdf"  # never mistake an old PDF for a new one
        for render in (render_playwright, render_chrome, render_weasyprint):
            try:
                render(src, made)
            except Exception as e:
                print(f"{render.__name__} unavailable: {str(e).splitlines()[0] if str(e) else e!r}", file=sys.stderr)
                continue
            if made.exists() and made.stat().st_size:
                shutil.copyfile(made, out)
                print(f"Made {out} ({render.__name__})")
                break
        else:
            print("No PDF renderer worked. Try: pip install weasyprint\n"
                  "or open the HTML in a browser and print to PDF.", file=sys.stderr)
            return 1

    warnings += check_pdf(out)
    if args.preview:
        warnings += make_previews(out)
    for w in warnings:
        print("WARNING:", w)
    if not warnings:
        print("No problems found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
