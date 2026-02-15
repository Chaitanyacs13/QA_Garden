import sys
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT_DIR))

from config.urls import PAGE_5_AA33_URL
from playwright.sync_api import expect
import re

def test_page_navigation_1(page):
    page.goto(PAGE_5_AA33_URL)
    page.locator('#logo').click()
    expect(page).to_have_url(re.compile(r"form"))

def test_page_checkbox_interactions_1(page):
    page.goto(PAGE_5_AA33_URL)
    page.locator('#checkbox-1').check()
    page.locator('#checkbox-2').check()
    page.locator('#checkbox-3').check()
    expect(page.locator('#checkbox-1')).to_be_checked()
    expect(page.locator('#checkbox-2')).to_be_checked()
    expect(page.locator('#checkbox-3')).to_be_checked()

def test_page_navigation_dropdown_1(page):
    page.goto(PAGE_5_AA33_URL)
    page.locator('#navbarDropdownMenuLink').click()
    page.locator('a.dropdown-item').click()
    expect(page).to_have_url(re.compile(r"autocomplete"))