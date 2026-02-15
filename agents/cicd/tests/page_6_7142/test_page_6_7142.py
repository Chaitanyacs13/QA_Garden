import sys
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT_DIR))

from config.urls import PAGE_6_7142_URL
from playwright.sync_api import expect
import re

def test_page_global_nav_1(page):
    page.goto(PAGE_6_7142_URL)
    page.locator('#logo').click()
    expect(page).to_have_url(re.compile(r"/"))

def test_page_navbar_form_2(page):
    page.goto(PAGE_6_7142_URL)
    page.locator('a.nav-link').click()
    expect(page).to_have_url(re.compile(r"/form"))

def test_page_navbar_components_3(page):
    page.goto(PAGE_6_7142_URL)
    page.locator('#navbarDropdownMenuLink').click()
    expect(page.locator('li.nav-item.dropdown')).to_be_visible()