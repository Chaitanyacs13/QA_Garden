import sys
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT_DIR))

from config.urls import PAGE_4_2B0A_URL
from playwright.sync_api import expect
import re

def test_page_global_nav(page):
    page.goto(PAGE_4_2B0A_URL)
    page.locator('#logo').click()
    expect(page).to_have_url(re.compile(r"/"))

def test_page_form_nav(page):
    page.goto(PAGE_4_2B0A_URL)
    page.locator('a.nav-link').click()
    expect(page).to_have_url(re.compile(r"/form"))

def test_page_primary_button(page):
    page.goto(PAGE_4_2B0A_URL)
    page.locator('button.btn.btn-lg.btn-primary').click()
    expect(page.locator('button.btn.btn-lg.btn-primary')).to_be_visible()

def test_page_success_button(page):
    page.goto(PAGE_4_2B0A_URL)
    page.locator('button.btn.btn-lg.btn-success').click()
    expect(page.locator('button.btn.btn-lg.btn-success')).to_be_visible()

def test_page_info_button(page):
    page.goto(PAGE_4_2B0A_URL)
    page.locator('button.btn.btn-lg.btn-info').click()
    expect(page.locator('button.btn.btn-lg.btn-info')).to_be_visible()

def test_page_warning_button(page):
    page.goto(PAGE_4_2B0A_URL)
    page.locator('button.btn.btn-lg.btn-warning').click()
    expect(page.locator('button.btn.btn-lg.btn-warning')).to_be_visible()

def test_page_danger_button(page):
    page.goto(PAGE_4_2B0A_URL)
    page.locator('button.btn.btn-lg.btn-danger').click()
    expect(page.locator('button.btn.btn-lg.btn-danger')).to_be_visible()

def test_page_link_button(page):
    page.goto(PAGE_4_2B0A_URL)
    page.locator('button.btn.btn-lg.btn-link').click()
    expect(page.locator('button.btn.btn-lg.btn-link')).to_be_visible()

def test_page_left_button(page):
    page.goto(PAGE_4_2B0A_URL)
    page.locator('button.btn.btn-lg.btn-primary').click()
    expect(page.locator('button.btn.btn-lg.btn-primary')).to_be_visible()

def test_page_middle_button(page):
    page.goto(PAGE_4_2B0A_URL)
    page.locator('button.btn.btn-lg.btn-primary').click()
    expect(page.locator('button.btn.btn-lg.btn-primary')).to_be_visible()

def test_page_right_button(page):
    page.goto(PAGE_4_2B0A_URL)
    page.locator('button.btn.btn-lg.btn-primary').click()
    expect(page.locator('button.btn.btn-lg.btn-primary')).to_be_visible()

def test_page_dropdown_button(page):
    page.goto(PAGE_4_2B0A_URL)
    page.locator('#btnGroupDrop1').click()
    expect(page.locator('a.dropdown-item')).to_be_visible()

def test_page_dropdown_link_1(page):
    page.goto(PAGE_4_2B0A_URL)
    page.locator('#btnGroupDrop1').click()
    page.locator('a.dropdown-item').click()
    expect(page).to_have_url(re.compile(r"#"))

def test_page_dropdown_link_2(page):
    page.goto(PAGE_4_2B0A_URL)
    page.locator('#btnGroupDrop1').click()
    page.locator('a.dropdown-item').click()
    expect(page).to_have_url(re.compile(r"#"))