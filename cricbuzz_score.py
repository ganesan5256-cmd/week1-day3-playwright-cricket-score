from playwright.sync_api import sync_playwright, TimeoutError

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    page = browser.new_page(
        viewport={"width": 1280, "height": 720}
    )

    try:
        page.goto(
            "https://www.cricbuzz.com/",
            wait_until="domcontentloaded",
            timeout=60000
        )

        print("Page title:", page.title())
        print("Page URL:", page.url)

        if "Access Denied" in page.title():
            print("Website access denied.")
            page.screenshot(path="debug.png")

        else:
            selector = "span.font-medium.text-cbTxtPrim.truncate"

            page.wait_for_selector(selector, timeout=30000)

            scores = page.locator(selector).all_inner_texts()

            valid_scores = [
                score.strip()
                for score in scores
                if score.strip()
            ]

            if valid_scores:
                print("\nCricket Scores:")

                for score in valid_scores:
                    print(score)

                page.screenshot(path="score.png")
                print("Screenshot saved as score.png")

            else:
                print("No scores available.")

    except TimeoutError:
        print("Timeout: Score element not found.")
        page.screenshot(path="debug.png")
        print("Debug screenshot saved.")

    finally:
        browser.close()