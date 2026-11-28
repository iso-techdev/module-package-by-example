from packages.browser_history import Browser

browser = Browser()

browser.visit("google.com")
browser.visit("youtube.com")
browser.visit("github.com")

print("\n--- Going Back ---")
browser.back()
browser.back()

print("\n--- Going Forward ---")
browser.forward()

print("\n--- Visiting a New Page ---")
browser.visit("wikipedia.org")

print("\n--- Trying Forward ---")
browser.forward()

print("\n--- Current Page ---")
browser.show_current_page()
