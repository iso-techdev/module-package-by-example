
from packages.browser_history import Browser
def main():
    browser = Browser()

    while True:
        print("\n===== Browser Navigation History =====")
        print("1. Visit a new page")
        print("2. Go back")
        print("3. Go forward")
        print("4. Show current page")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            url = input("Enter website URL: ")
            browser.visit(url)

        elif choice == "2":
            browser.back()

        elif choice == "3":
            browser.forward()

        elif choice == "4":
            browser.show_current_page()

        elif choice == "5":
            print("Exiting browser. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
