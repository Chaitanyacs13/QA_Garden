import sys
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT_DIR))

from config.urls import PAGE_9_E3BD_URL
from playwright.sync_api import expect
import re

def test_page_navbar_form(page):
    page.goto(PAGE_9_E3BD_URL)
    page.locator('#logo').click()
    page.locator('a.nav-link').click()
    expect(page).to_have_url(re.compile(r"form"))

def test_page_navbar_components(page):
    page.goto(PAGE_9_E3BD_URL)
    page.locator('#navbarDropdownMenuLink').click()
    expect(page.locator('#navbarDropdownMenuLink')).to_be_visible(timeout=10000)

def test_page_formy_logo(page):
    page.goto(PAGE_9_E3BD_URL)
    page.locator('#logo').click()
    expect(page).to_have_url(re.compile(r"/"))