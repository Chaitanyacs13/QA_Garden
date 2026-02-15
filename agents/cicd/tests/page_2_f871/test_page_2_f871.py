import sys
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT_DIR))

from config.urls import PAGE_2_F871_URL
from playwright.sync_api import expect
import re

def test_page_global_nav(page):
    page.goto(PAGE_2_F871_URL)
    page.locator('a.nav-link').click()
    expect(page).to_have_url(re.compile(r"/form"))

def test_page_login_flow(page):
    page.goto(PAGE_2_F871_URL)
    page.locator('#first-name').fill('John Doe')
    page.locator('#last-name').fill('Doe')
    page.locator('#job-title').fill('Software Engineer')
    page.locator('a.btn.btn-lg.btn-primary').click()
    expect(page).to_have_url(re.compile(r"/thanks"))

def test_page_radio_button(page):
    page.goto(PAGE_2_F871_URL)
    page.locator('#radio-button-1').click()
    expect(page.locator('#radio-button-1')).to_be_checked()

def test_page_checkbox(page):
    page.goto(PAGE_2_F871_URL)
    page.locator('#checkbox-1').click()
    expect(page.locator('#checkbox-1')).to_be_checked()

def test_page_datepicker(page):
    page.goto(PAGE_2_F871_URL)
    page.locator('#datepicker').fill('12/25/2022')
    expect(page.locator('#datepicker')).to_have_value('12/25/2022')