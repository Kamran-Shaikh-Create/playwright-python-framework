from playwright.sync_api import expect


def test_add_row(page, exceptions_page):
    exceptions_page.add_row()

def test_edit_row(page, exceptions_page):
    exceptions_page.edit_row()
    exceptions_page.edit_row_data("Burger")
    exceptions_page.save_row()
    expect(exceptions_page.confirmation).to_have_text('Row 1 was saved')

def test_remove_row(page, exceptions_page):
    exceptions_page.add_row().remove_row()
    expect(exceptions_page.confirmation).to_have_text('Row 2 was removed')
