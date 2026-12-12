from pathlib import Path
from playwright.sync_api import sync_playwright
from playwright.sync_api import TimeoutError

URL = "https://www.cricbuzz.com/"

SELECTOR = 'a.bg-cbWhite[href*="/live-cricket-scores/151217/"]'

SCREENSHOT = Path(__file__).parent / "score.png"

with sync_playwright() as p:

    browser = p.chromium.launch(
        channel="chrome",
        headless=False
    )

    page = browser.new_page()

    try:
        page.goto(URL, wait_until="domcontentloaded")

        score_element = page.locator(SELECTOR).first

        score_element.wait_for(
            state="visible",
            timeout=30000
        )

        score = score_element.inner_text()

        print("\nCRICBUZZ CRICKET SCORE")
        print("-" * 40)
        print(score)
        print("-" * 40)

        page.screenshot(path=str(SCREENSHOT))

        print("Screenshot saved:", SCREENSHOT)

    except TimeoutError as e:
        print("Timeout Error:", e)
        print("Page URL:", page.url)
        print("Page Title:", page.title())

        page.screenshot(
            path=str(SCREENSHOT.parent / "debug.png")
        )

        print("Debug screenshot saved.")

    finally:
        browser.close()
        