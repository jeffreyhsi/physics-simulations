#!/usr/bin/env python3
"""Make assets/previews/<name>.jpg (720x450) for one or more simulations.

Usage:  python3 tools/preview.py determining-the-spring-constant [more-names ...]

Some pages load Tailwind from cdn.tailwindcss.com, which the cloud sandbox blocks. For those, install a local copy
(npm install @tailwindcss/browser@4 in a scratch folder) and set
    TAILWIND_JS=/path/to/node_modules/@tailwindcss/browser/dist/index.global.js
PREVIEW_OUT overrides the output folder (used for testing)."""
import io, os, sys
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get('PREVIEW_OUT') or os.path.join(ROOT, 'assets', 'previews')
TW = os.environ.get('TAILWIND_JS')
tw_body = open(TW, encoding='utf-8').read() if TW else None

def main(names):
    os.makedirs(OUT, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for name in names:
            name = name[:-5] if name.endswith('.html') else name
            ctx = browser.new_context(viewport={'width': 1280, 'height': 800})
            if tw_body:
                ctx.route('https://cdn.tailwindcss.com/**', lambda r: r.fulfill(status=200, content_type='application/javascript', body=tw_body))
            page = ctx.new_page()
            page.goto('file://' + os.path.join(ROOT, name + '.html'), timeout=20000)
            page.wait_for_timeout(2000)
            page.add_style_tag(content='.hsi-save{display:none!important}')  # keep the status badge out of the preview
            png = page.screenshot()
            Image.open(io.BytesIO(png)).convert('RGB').resize((720, 450), Image.LANCZOS).save(
                os.path.join(OUT, name + '.jpg'), 'JPEG', quality=78, optimize=True, progressive=True)
            print('preview written:', name)
            ctx.close()
        browser.close()

if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
