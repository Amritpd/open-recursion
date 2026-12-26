"""Optional browser regression check for the static atlas. No data downloads."""
import argparse
import json
from pathlib import Path

from playwright.sync_api import sync_playwright


def check(browser, width):
    page = browser.new_page(viewport={"width": width, "height": 860})
    errors, requests = [], []
    page.on("pageerror", lambda error: errors.append(error))
    page.on("request", lambda request: requests.append(request.url))
    page.goto(Path(__file__).with_name("index.html").resolve().as_uri())
    page.set_default_timeout(5000)
    for case in page.locator("#cases button").all():
        case.click()
        nodes = page.locator(".node")
        count = nodes.count()
        assert count > 1 and page.locator("[data-relation]").count() > 0
        for node in nodes.all():
            title = node.locator("b").inner_text()
            node.press("Enter")
            assert page.locator("#title").inner_text() == title
            assert page.locator("#source").get_attribute("href").startswith("https://")
        page.locator("#list").click()
        assert nodes.count() == count
        page.locator("#graph").click()
        assert page.evaluate("document.body.scrollWidth <= innerWidth")
        with page.expect_download() as download:
            page.locator("#save").click()
        payload = json.loads(download.value.path().read_text(encoding="utf-8"))
        assert len(payload["trail"]["nodes"]) == count
    page.locator("#cases button").first.click()
    page.locator("#node-elizondo").click()
    page.locator("#trace").check()
    assert page.locator("#node-basis").count() == 1
    assert page.locator("#node-grothman").count() == 0
    page.reload()
    assert page.locator("#title").inner_text() == "Luis Elizondo"
    assert not errors, errors
    assert all(url.startswith(("file:", "blob:")) for url in requests)
    page.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chromium", help="optional path to an existing Chromium executable")
    args = parser.parse_args()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=args.chromium)
        for width in (375, 1360):
            check(browser, width)
            print(f"Browser checks passed at {width}px")
        browser.close()
