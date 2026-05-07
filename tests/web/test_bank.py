import allure
import pytest
from data.web.bank_data import *
from data.web.bank_ddt_data import *
from extensions.web_verifications import WebVerify
from workflows.web.bank_flows import BankFlows

class TestBankWeb:

    # def test01_user_registration_flow(self,bank_flows:BankFlows):
    #     bank_flows.navigate_to_login_page()
    #     bank_flows.navigate_to_register_page()
    #     bank_flows.sign_up("yarudarbao+test@gmail.com", "12345678","12345678")
    #     header = bank_flows.verify_page.verification_header 
    #     print(header.inner_text())
    #     WebVerify.text(header, "Verify your email")
    #     import time
    #     print("Go to your email now and type the code in the browser!")
    #     time.sleep(60)
      

    @allure.title("User Login Validation")
    @allure.description("DDT: Validate Positive and Negative login scenarios and dashboard access.")
    def test_user_login_validation(self, bank_flows: BankFlows):
        bank_flows.navigate_to_login_page()
        bank_flows.sign_in("yarudarbao+test@gmail.com", "12345678")
        print(bank_flows.overview.header.inner_text())
        WebVerify.contain_text(bank_flows.overview.header, "yaru")

    @allure.title("Transactions Display Limit")
    @allure.description("Ensure the 'Recent Transactions' table displays a maximum of 4 entries.")
    def test_recent_transactions_display_limit(self, dashboard: BankFlows):
        trans_count = dashboard.get_count(dashboard.overview.transactions)
        # שים לב: בטבלה רשמנו 4, בקוד כתבת 5. ודא מה הציפייה הנכונה
        WebVerify.numbers_are_equal(trans_count, 5, "Transaction count does not match limit")

    @allure.title("Header Date Accuracy")
    @allure.description("Verify the dashboard date matches the current system date and required format.")
    def test_header_date_accuracy(self, dashboard: BankFlows):
        actual_datetime = dashboard.get_actual_date_time()
        account_datetime = dashboard.get_inner_text(dashboard.overview.date_view)
        WebVerify.strings_are_equal(actual_datetime, account_datetime, "Datetime does not match system date")

    @allure.title("Help Center Accessibility")
    @allure.description("Detect dead links or lack of response when clicking the 'Help' icon (Bug Detection).")
    @pytest.mark.xfail(reason="BUG: Help button clicked but URL did not change")
    def test_help_center_accessibility(self, dashboard: BankFlows):
        initial_url = dashboard.page.url
        final_url = dashboard.click_help_and_get_url()
        WebVerify.strings_are_not_equal(final_url, initial_url, "BUG: Help button clicked but URL did not change!")

    @allure.title("Notifications Panel Trigger")
    @allure.description("Verify that the 'Alerts' icon successfully triggers the notification sidebar or panel.")
    @pytest.mark.xfail(reason="BUG: Notification button clicked but URL did not change")
    def test_notifications_panel_trigger(self, dashboard: BankFlows):
        initial_url = dashboard.page.url
        final_url = dashboard.get_alert_notification_url()
        WebVerify.strings_are_not_equal(final_url, initial_url, "BUG: Bell button clicked but URL did not change!")

    @allure.title("Balance Privacy Toggle")
    @allure.description("Validate that clicking the 'Eye' icon toggles the visibility of the balance (Privacy Mode).")
    def test_balance_privacy_toggle(self, dashboard: BankFlows):
        initial_balance = dashboard.get_balance_amount()
        dashboard.click_hidden_eye()
        hidden_balance = dashboard.get_balance_amount()
        WebVerify.strings_are_not_equal(initial_balance, hidden_balance, "Balance was not hidden after toggle")

    @allure.title("Quick Actions Navigation")
    @allure.description("DDT: Verify that all Quick Action buttons (Transfer, Deposit, etc.) navigate to correct URLs.")
    @pytest.mark.parametrize("navi_button, exp_url", QUICK_NAVI)
    def test_quick_actions_navigation_ddt(self, dashboard: BankFlows, navi_button, exp_url):
        button_locator = getattr(dashboard.overview, navi_button)
        final_url = dashboard.navigate_and_get_url(button_locator)
        WebVerify.url_contains(final_url, exp_url)