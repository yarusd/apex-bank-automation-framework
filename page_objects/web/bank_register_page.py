from playwright.sync_api import Page
class BankRegisterPage:
    def __init__(self,page:Page):
        self.register_header = page.locator("[class*='text-xl sm:text']")
        self.email_field = page.locator("#email")
        self.password_field = page.locator("#password")
        self.confirm_pass = page.locator("#confirmPassword")
        self.create_account_button = page.locator("[type='submit']")
        self.back_to_sign_in = page.locator("[class*='lucide lucide-arrow']")
        