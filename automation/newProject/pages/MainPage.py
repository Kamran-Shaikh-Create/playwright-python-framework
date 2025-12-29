from automation.newProject.pages.practicePage import PracticePage

class MainPage:
    def __init__(self, page):
        self.page = page

    def navigate_to_base_website(self):
        self.page.goto("https://practicetestautomation.com/")

    def navigateToPracticePage(self):
         self.page.locator(".menu-item-20").click()
         practice_Page = PracticePage(self.page)
         return practice_Page
