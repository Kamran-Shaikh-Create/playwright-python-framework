from playwright.sync_api import expect


class ExceptionsPage:
    def __init__(self, page):
        self.page = page
        self.add_btn = page.locator('#add_btn')
        self.confirmation = page.locator('#confirmation')
        self.edit_btn = page.locator('#edit_btn')
        self.input_data = page.locator('.input-field')
        self.save_btn = page.locator('#save_btn')
        self.remove_btn = page.locator('#remove_btn')
        self.row1 = page.locator('#row1')
        self.row2 = page.locator('#row2')

    def add_row(self):
        self.add_btn.click()
        expect(self.confirmation).to_have_text('Row 2 was added')
        expect(self.row1).to_be_visible()
        loc = self.row2
        self.row2.wait_for(state="visible")
        expect(loc).to_be_visible()
        return self

    def edit_row(self):
        self.edit_btn.click()

    def edit_row_data(self, inputData):
        self.input_data.fill(inputData)

    def save_row(self):
        self.save_btn.click()

    def remove_row(self):
        self.remove_btn.click()
