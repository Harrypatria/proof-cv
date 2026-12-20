#!/usr/bin/env python3
"""Render and annotate the synthetic before/after demo with Playwright."""
from pathlib import Path
import argparse
ROOT = Path(__file__).resolve().parents[1]

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--output', default='docs/images/proof-cv-before-after.png')
    ap.add_argument('--browser-executable', help='Optional path to an installed Chromium/Chrome binary')
    args = ap.parse_args()
    try:
        from playwright.sync_api import sync_playwright
        from PIL import Image, ImageDraw, ImageFont
    except ImportError as exc:
        raise SystemExit("Install the optional visual extra: pip install -e '.[visual]'") from exc
    html = (ROOT/'docs/demo/preview.html').read_text(encoding='utf-8')
    out = (ROOT/args.output).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, executable_path=args.browser_executable)
        page = browser.new_page(viewport={'width':1440,'height':960}, device_scale_factor=1)
        page.set_content(html, wait_until='load')
        assert page.locator('.panel').count() == 2
        assert page.locator('.ref').inner_text() == '[EVIDENCE: PROJ-001]'
        page.screenshot(path=str(out), full_page=True)
        browser.close()
    image = Image.open(out).convert('RGB')
    font_path = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    regular_path = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    try:
        bold = ImageFont.truetype(font_path, 22)
        regular = ImageFont.truetype(regular_path, 16)
    except OSError:
        bold = ImageFont.load_default(); regular = ImageFont.load_default()
    draw = ImageDraw.Draw(image)
    for x,y,n in [(88,390,'1'),(88,510,'2'),(1350,400,'3'),(1350,625,'4')]:
        draw.ellipse((x-21,y-21,x+21,y+21),fill='#142b3b',outline='white',width=3)
        draw.text((x-7,y-14),n,font=bold,fill='white')
    strip = 76
    canvas = Image.new('RGB',(image.width,image.height+strip),'#10212e')
    canvas.paste(image,(0,0)); d = ImageDraw.Draw(canvas)
    d.text((48,image.height+12),'ANNOTATION KEY',font=bold,fill='white')
    x=270
    for n,label in [('1','Generic claim'),('2','Missing proof'),('3','Specific action + scope'),('4','Evidence ID + source')]:
        d.ellipse((x,image.height+19,x+26,image.height+45),fill='#2b5b7b',outline='white',width=1)
        d.text((x+9,image.height+20),n,font=regular,fill='white')
        d.text((x+36,image.height+20),label,font=regular,fill='#e8f0f5'); x+=280
    annotated = out.with_name('proof-cv-before-after-annotated.png')
    canvas.save(annotated,optimize=True)
    # Crops retain the real browser-rendered BEFORE and AFTER card contents.
    for name,box in [('before',(110,315,700,925)),('after',(705,315,1305,925))]:
        crop = image.crop(box); cd = ImageDraw.Draw(crop)
        cd.rounded_rectangle((14,14,164,56),radius=12,fill='#142b3b')
        cd.text((30,22),name.upper(),font=regular,fill='white')
        crop.save(out.with_name(f'proof-cv-{name}.png'),optimize=True)
    print(f'[PASS] Rendered and annotated synthetic demo: {out.parent}')

if __name__ == '__main__': main()
