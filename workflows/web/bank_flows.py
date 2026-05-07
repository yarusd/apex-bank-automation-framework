import allure
from playwright.sync_api import Page
from datetime import datetime
from data.web.bank_data import *
from extensions.ui_actions import UIActions
from page_objects.web.bank_home_page import BankHomePage
from page_objects.web.bank_login_page import BankLoginPage
from page_objects.web.bank_register_page import BankRegisterPage
from page_objects.web.bank_verification_page import BankVerificationPage
from page_objects.web.dashboard_page import OverviewPage
from page_objects.web.side_menu_page import SideMenuPage

class BankFlows:
    def __init__(self,page:Page):
        self.page = page
        self.login = BankLoginPage(page)
        self.home = BankHomePage(page)
        self.register = BankRegisterPage(page)
        self.verify_page = BankVerificationPage(page)
        self.overview = OverviewPage(page)
        self.side_menu = SideMenuPage(page)

    @allure.step("Sign in with email: {email}")
    def sign_in(self, email: str, password: str) -> None:
        UIActions.update_text(self.login.email_field, email)
        UIActions.update_text(self.login.password_field, password)
        UIActions.click(self.login.sign_in_button)

    @allure.step("Navigate to URL: {url}")
    def navigate_to(self, url: str) -> None:
        UIActions.navigate_to(self.page, url)

    @allure.step("Sign up new user with email: {email}")
    def sign_up(self, email: str, password: str, confirm_pass: str) -> None:
        self.register.register_header.wait_for(state="visible")
        UIActions.update_text(self.register.email_field, email)
        UIActions.update_text(self.register.password_field, password)
        UIActions.update_text(self.register.confirm_pass, confirm_pass)
        UIActions.click(self.register.create_account_button)

    @allure.step("Get text from header element")
    def get_header(self, element) -> str:
        return UIActions.get_text(element)

    @allure.step("Navigate from Home to Login page")
    def navigate_to_login_page(self) -> None:
        UIActions.click(self.home.login_button)

    @allure.step("Navigate from Login to Register page")
    def navigate_to_register_page(self) -> None:
        UIActions.click(self.login.need_account_button)

    @allure.step("Get element count")
    def get_count(self, elem) -> int:
        return UIActions.count(elem)

    @allure.step("Get current system date and time")
    def get_actual_date_time(self) -> str:
        current_date = datetime.now().strftime("%a, %b %#d %Y")
        return current_date

    @allure.step("Get inner text from element")
    def get_inner_text(self, elem) -> str:
        return UIActions.get_text(elem)

    @allure.step("Get portfolio balance amount")
    def get_balance_amount(self) -> str:
        balance = self.overview.portfolio_balance
        return UIActions.get_text(balance)

    @allure.step("Click on hidden eye icon")
    def click_hidden_eye(self) -> None:
        UIActions.click(self.overview.hidden_eye_icon)

    @allure.step("Click notification bell and get URL")
    def get_alert_notification_url(self) -> str:
        UIActions.click(self.overview.bell_button)
        return self.page.url

    @allure.step("Click help icon and get URL")
    def click_help_and_get_url(self) -> str:
        UIActions.click(self.overview.help_button)
        return self.page.url

    @allure.step("Navigate via quick action and get URL")
    def navigate_and_get_url(self, button_locator) -> str:
        UIActions.click(button_locator)
        self.page.wait_for_timeout(500)
        final_url = self.page.url
        self.page.go_back()
        return final_url

    @allure.step("Verify email logic with OTP")
    def verify_email_logic(self, email: str) -> None:
        otp_code = "123456" 
        self.verify_page.fill_otp(otp_code)
        self.verify_page.click_verify()

    @allure.step("Complete email verification process")
    def complete_verification(self) -> None:
        otp_code = "123456"
        UIActions.update_text(self.verify_page.digits_field, otp_code)
        UIActions.click(self.verify_page.verify_email_button)