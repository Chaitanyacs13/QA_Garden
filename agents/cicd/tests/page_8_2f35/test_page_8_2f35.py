import sys
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT_DIR))

from config.urls import PAGE_8_2F35_URL
from playwright.sync_api import expect
import re

def test_page_navigation_1(page):
    page.goto(PAGE_8_2F35_URL)
    page.locator('#logo').click()
    expect(page).to_have_url(re.compile(r"/"))

def test_page_navigation_2(page):
    page.goto(PAGE_8_2F35_URL)
    page.locator('a.nav-link').click()
    expect(page).to_have_url(re.compile(r"/form"))

def test_page_dropdown_1(page):
    page.goto(PAGE_8_2F35_URL)
    page.locator('#dropdownMenuButton').click()
    expect(page.locator('div.dropdown')).to_be_visible()