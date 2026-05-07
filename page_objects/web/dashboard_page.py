from playwright.sync_api import Page
class OverviewPage:
    def __init__(self,page:Page):
        self.header = page.locator("[class^='font-heading text-base']")
        self.quick_summery = page.locator("p.font-heading.text-lg")
        self.portfolio_balance = page.locator("h2.font-heading")
        self.date_view = page.locator("//div[@class='flex items-center gap-2']/span")
        self.help_button = page.locator("[class^='lucide lucide-circle-help']")
        self.bell_button = page.locator("[class^='lucide lucide-bell']")

        self.transfer_action = page.locator("[d='m21.854 2.147-10.94 10.939']")
        self.deposit_action = page.get_by_role("link", name="deposit")
        self.pay_bills_action = page.get_by_role("link", name="pay bills")
        self.qr_pay_action = page.get_by_role("link", name="QR Pay")
        self.view_all_button = page.locator("[class^='lucide lucide-arrow-right']")
        self.transactions = page.locator("[class^='flex items-center gap-4']")


        # self.view_all_button = page.get_by_role("link", name="View All")
        # self.transfer_action = page.locator("[class^='lucide lucide-send w-4.5']")
        # self.desposit_action = page.locator("[class^='lucide lucide-download w-4.5']")
        # self.pay_bills_action = page.locator("[class^='lucide lucide-credit-card w-4 h-4']")
        # self.qr_pay_action = page.locator("[class^='lucide lucide-qr-code w-4.5']")

        # self.transactions = page.locator("div.flex.items-center.gap-4")

        self.hidden_eye_icon = page.locator("[class^='lucide lucide-eye']")


        self.total_balance = page.locator("div").filter(has_text="₪").first # יתפוס את היתרה הראשונה
        
     