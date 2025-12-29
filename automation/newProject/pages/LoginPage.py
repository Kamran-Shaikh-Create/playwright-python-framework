from playwright.sync_api import expect


class Login_Page:
    def __init__(self,page):
        self.page = page

    def login(self, username, password):
        self.page.locator('#username').fill(username)
        self.page.locator('#password').fill(password)
        self.page.get_by_role("button",name="Submit").click()

    def assert_login_success(self, message):
        expect(self.page.locator('.post-title')).to_have_text(message)
        print(self.page.locator('.post-title').text_content())

    def assert_correct_url(self):
        expect(self.page).to_have_url("https://practicetestautomation.com/logged-in-successfully/")
        print(f"URL : {self.page.url}")

    def assert_login_fail(self, message):
        expect(self.page.locator('#error')).to_have_text(message)
        print(self.page.locator('#error').text_content())