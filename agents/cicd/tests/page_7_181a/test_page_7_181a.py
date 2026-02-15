import sys
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT_DIR))

from config.urls import PAGE_7_181A_URL
from playwright.sync_api import expect
import re

def test_page_navigation_1(page):
    page.goto(PAGE_7_181A_URL)
    page.locator('#logo').click()
    expect(page).to_have_url(re.compile(r"/"))

def test_page_navigation_2(page):
    page.goto(PAGE_7_181A_URL)
    page.locator('a.nav-link').click()
    expect(page).to_have_url(re.compile(r"/form"))

def test_page_drag_drop_1(page):
    page.goto(PAGE_7_181A_URL)
    expect(page.locator('#box')).to_be_visible(timeout=10000)