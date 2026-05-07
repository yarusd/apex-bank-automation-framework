from playwright.sync_api import Page
class SideMenuPage:
    def __init__(self,page:Page):
        self.side_menu_nav = page.locator("span.flex-1")
        self.overview_nav = page.get_by_role("link", name="Overview")
        self.transfer_funds_nav = page.get_by_role("link", name="Transfer Funds")
        self.transactions_nav = page.get_by_role("link", name="Transactions")
        self.accounts_nav = page.get_by_role("link", name="Accounts")
        self.settings_nav = page.get_by_role("link", name="Settings")
        self.sign_out_button = page.get_by_role("button", name="Sign Out")