import sys
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT_DIR))

from config.urls import PAGE_10_BE84_URL
from playwright.sync_api import expect
import re

def test_page_global_nav_1(page):
    page.goto(PAGE_10_BE84_URL)
    page.locator('#logo').click()
    expect(page).to_have_url(re.compile(r"/"))

def test_page_nav_form_2(page):
    page.goto(PAGE_10_BE84_URL)
    page.locator('a.nav-link').click()
    expect(page).to_have_url(re.compile(r"/form"))

def test_page_file_upload_3(page):
    page.goto(PAGE_10_BE84_URL)
    page.locator('button.btn.btn-secondary.btn-choose').click()
    expect(page.locator('input[type="file"]')).to_be_visible(timeout=10000)

def test_page_reset_button_4(page):
    page.goto(PAGE_10_BE84_URL)
    page.locator('button.btn.btn-warning.btn-reset').click()
    expect(page.locator('input[type="file"]')).to_be_empty()