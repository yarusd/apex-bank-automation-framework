from playwright.sync_api import Page
class BankLoginPage:
    def __init__(self,page:Page):
        self.login_header = page.locator("[class*='text-slate-500 text']")
        self.email_field = page.locator("#email")
        self.password_field = page.locator("#password")
        self.sign_in_button = page.locator("[type='submit']")
        self.forgot_password_button = page.get_by_text("Forgot password?")
        self.need_account_button = page.locator("[class^='font-medium text-slate']")
        self.google_sign_button = page.locator("[class='h-5 w-5']")
