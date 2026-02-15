import sys
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT_DIR))

from config.urls import PAGE_3_9DDB_URL
from playwright.sync_api import expect
import re

def test_page_navigation_1(page):
    page.goto(PAGE_3_9DDB_URL)
    page.locator('#logo').click()
    expect(page).to_have_url(re.compile(r"/"))

def test_page_navigation_2(page):
    page.goto(PAGE_3_9DDB_URL)
    page.locator('a.nav-link').click()
    expect(page).to_have_url(re.compile(r"/form"))

def test_page_autocomplete_1(page):
    page.goto(PAGE_3_9DDB_URL)
    page.locator('#autocomplete').fill("123 Main St")
    expect(page.locator('strong')).to_be_visible()

def test_page_address_form_1(page):
    page.goto(PAGE_3_9DDB_URL)
    page.locator('#street_number').fill("123")
    page.locator('#route').fill("Main St")
    page.locator('#locality').fill("Anytown")
    page.locator('#administrative_area_level_1').fill("CA")
    page.locator('#postal_code').fill("12345")
    page.locator('#country').fill("USA")
    expect(page.locator('strong')).to_be_visible()