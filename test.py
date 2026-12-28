from playwright.sync_api import sync_playwright
from pathlib import Path
import re

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width":375,"height":800})
    page.goto(Path(__file__).with_name("index.html").as_uri())
    for mode in range(3):
        page.select_option("select", index=mode)
        for i in range(30):
            value, source, target = re.findall(r'-?[A-F0-9]+',page.inner_text('h2'))
            n = int(value,int(source))
            if mode:
                fits = -16 <= n <= 15 if mode == 2 else 0 <= n <= 31
                result = format(n%32,'05b') if fits else 'X'
            else:
                result = format(n,{'2':'b','8':'o','10':'d','16':'X'}[target])
            page.fill('input',result)
            page.press('input','Enter')
            assert page.inner_text('[role=status]').startswith('Correct!')
            page.press('#next','Enter')
    assert page.evaluate('document.body.scrollWidth<=innerWidth')
    browser.close()
