"""
TOPIC: Playwright (sync API)
WHAT:  Browser automation
USE:   End to end UI tests
NOTE:  pip install playwright, then: playwright install chromium

Drives a real browser like a user. Playwright waits for elements, so tests
are less flaky.
"""
from playwright.sync_api import sync_playwright, expect

HTML = """<h1>Demo</h1><label>Name <input id="n"></label>
<label><input type="checkbox">Agree</label>
<select aria-label="Color"><option>red</option><option>blue</option></select>
<button onclick="this.textContent='Saved'">Save</button>"""

with sync_playwright() as p:
    # === 1. BROWSER AND PAGE ===
    # headless means no visible window (CI); use False to watch while debugging.
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    # goto(url) opens a site; set_content() loads HTML directly
    page.set_content(HTML)

    # === 2. LOCATORS (prefer role and label) ===
    # A locator describes how to find an element; it is looked up again at each
    # use.
    heading = page.get_by_role("heading", name="Demo")
    name = page.get_by_label("Name")
    button = page.get_by_role("button")

    # also: get_by_text, get_by_placeholder, get_by_test_id, locator(css)

    # === 3. ACTIONS ===
    # What a user does: type, press keys, tick, select, click.
    name.fill("Sam")
    name.press("Tab")
    page.get_by_label("Agree").check()
    page.get_by_label("Color").select_option("blue")
    button.click()

    # also: hover(), dblclick(), uncheck(), set_input_files()

    # === 4. READ VALUES ===
    # Reads the value right now, without waiting for it to change.
    print(heading.inner_text())      # Demo
    print(name.input_value())        # Sam
    print(page.locator("option").count())  # 2

    # === 5. ASSERTIONS (retry automatically) ===
    # Use expect() for checks: it waits until true or times out.
    expect(button).to_have_text("Saved")
    expect(heading).to_be_visible()
    expect(name).to_have_value("Sam")
    expect(page.get_by_label("Agree")).to_be_checked()

    # === 6. SCREENSHOT ===
    # Evidence for bug reports and failed tests.
    image = page.screenshot()        # path="a.png" saves a file

    browser.close()

# === 7. GOTCHAS ===
# Don't use sleep(); actions and expect() already wait
