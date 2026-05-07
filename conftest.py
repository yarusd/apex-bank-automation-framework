import os
import pytest
from pytest import FixtureRequest
from playwright.sync_api import Playwright
from data.api.chuck_api_data import *
from data.web.bank_data import *
from utils.common_ops import load_config
from utils.fixture_helpers import get_browser
from workflows.web.bank_flows import BankFlows

# Load the configuration
CONFIG = load_config()     

@pytest.fixture(scope="class")
def page(playwright: Playwright, request:FixtureRequest):
    browser = get_browser(playwright,CONFIG["BROWSER_TYPE"].lower())
    context = browser.new_context(no_viewport=True)        
    page = context.new_page()
    page.goto(BANK_URL)
    yield page    
    page.close()
    context.close()
    browser.close()


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    state_path = "state.json"
    if os.path.exists(state_path):
        return {
            **browser_context_args,
            "storage_state": state_path
        }
    return browser_context_args

@pytest.fixture
def dashboard(bank_flows: BankFlows):
    bank_flows.page.goto("https://my-vault-bank-app.base44.app/dashboard")
    return bank_flows


@pytest.fixture
def bank_flows(page):
    return BankFlows(page)


@pytest.fixture(scope= "class")
def request_context(playwright: Playwright, request:FixtureRequest):
    request_context=playwright.request.new_context(base_url=CHUCK_BASE_URL)
    yield request_context
    request_context.dispose()



