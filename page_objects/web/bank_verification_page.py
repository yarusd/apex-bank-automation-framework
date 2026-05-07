from playwright.sync_api import Page
class BankVerificationPage:
    def __init__(self,page:Page):
        self.verification_header = page.locator("[class*='text-xl sm:text']")
        self.digits_field = page.locator("//div[@class='flex items-center justify-center gap-1.5']/input[1]")
        self.invalid_digits_msg = page.locator("[class^='[&_p]:leading-relaxed']")
        self.verify_email_button = page.locator("[type='submit']")
        self.resend_code_button = page.get_by_text("Resend")
        self.back_to_sign_in = page.locator("[class*='lucide lucide-arrow']")