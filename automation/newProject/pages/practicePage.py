from playwright.sync_api import Page

from automation.newProject.pages.LoginPage import Login_Page


class PracticePage:

    def __init__(self, page):
        self.page = page

    def navigateToTestLoginPage(self):
        self.page.get_by_role("link",name="Test Login Page").click()
        loginPage = Login_Page(self.page)
        return loginPage

    def navigateToTestExceptionsPage(self):
        self.page.get_by_role("link",name="Test Exceptions").click()

    def navigateToTestTablePage(self):
        self.page.get_by_role("link",name="Test Table").click()
