"""Regenerates og.png and the PNG icons. Needs: pip install playwright, and Chrome.
Run from the project root while a local server serves ./generator on port 8766:
    (cd generator && python3 -m http.server 8766) &   then   python3 generator/tools/make_images.py
"""
import asyncio, os
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(HERE, "..", "assets", "img")
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1200, "height": 630})
        await pg.goto("http://localhost:8766/tools/og.html"); await pg.wait_for_timeout(1200)
        await pg.screenshot(path=os.path.join(IMG, "og.png"))
        src = open(os.path.join(HERE, "icon.html")).read()
        for name, size, rx in (("apple-touch-icon.png", 180, "0"), ("icon-512.png", 512, "11"), ("icon-192.png", 192, "11")):
            pg = await b.new_page(viewport={"width": size, "height": size})
            await pg.set_content(src.replace("RX", rx)); await pg.screenshot(path=os.path.join(IMG, name), omit_background=True)
        await b.close()
asyncio.run(main())
