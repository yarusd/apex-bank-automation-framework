from playwright.sync_api import Page

class BankHomePage:
    def __init__(self,page:Page):
        self.header = page.locator("[data-test='title']")
        self.open_account = page.locator("//div[@class='flex items-center gap-3']/button[2]")
        self.login_button = page.locator("//div[@class='flex items-center gap-3']/button[1]")