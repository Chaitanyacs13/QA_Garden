import sys
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT_DIR))

from config.urls import PAGE_1_CDBD_URL
from playwright.sync_api import expect
import re

def test_page_global_nav(page):
    page.goto(PAGE_1_CDBD_URL)
    page.locator('#logo').click()
    expect(page).to_have_url(re.compile(r"/"))

def test_page_form_components(page):
    page.goto(PAGE_1_CDBD_URL)
    page.locator('a.nav-link').click()
    expect(page).to_have_url(re.compile(r"/form"))

def test_page_autocomplete(page):
    page.goto(PAGE_1_CDBD_URL)
    page.locator('a.btn.btn-lg').click()
    expect(page).to_have_url(re.compile(r"/autocomplete"))

def test_page_buttons(page):
    page.goto(PAGE_1_CDBD_URL)
    page.locator('a.btn.btn-lg').click()
    expect(page).to_have_url(re.compile(r"/buttons"))

def test_page_checkbox(page):
    page.goto(PAGE_1_CDBD_URL)
    page.locator('a.btn.btn-lg').click()
    expect(page).to_have_url(re.compile(r"/checkbox"))

def test_page_datepicker(page):
    page.goto(PAGE_1_CDBD_URL)
    page.locator('a.btn.btn-lg').click()
    expect(page).to_have_url(re.compile(r"/datepicker"))

def test_page_drag_and_drop(page):
    page.goto(PAGE_1_CDBD_URL)
    page.locator('a.btn.btn-lg').click()
    expect(page).to_have_url(re.compile(r"/dragdrop"))

def test_page_dropdown(page):
    page.goto(PAGE_1_CDBD_URL)
    page.locator('a.btn.btn-lg').click()
    expect(page).to_have_url(re.compile(r"/dropdown"))

def test_page_enabled_and_disabled_elements(page):
    page.goto(PAGE_1_CDBD_URL)
    page.locator('a.btn.btn-lg').click()
    expect(page).to_have_url(re.compile(r"/enabled"))

def test_page_file_upload(page):
    page.goto(PAGE_1_CDBD_URL)
    page.locator('a.btn.btn-lg').click()
    expect(page).to_have_url(re.compile(r"/fileupload"))

def test_page_key_and_mouse_press(page):
    page.goto(PAGE_1_CDBD_URL)
    page.locator('a.btn.btn-lg').click()
    expect(page).to_have_url(re.compile(r"/keypress"))

def test_page_modal(page):
    page.goto(PAGE_1_CDBD_URL)
    page.locator('a.btn.btn-lg').click()
    expect(page).to_have_url(re.compile(r"/modal"))

def test_page_page_scroll(page):
    page.goto(PAGE_1_CDBD_URL)
    page.locator('a.btn.btn-lg').click()
    expect(page).to_have_url(re.compile(r"/scroll"))

def test_page_radio_button(page):
    page.goto(PAGE_1_CDBD_URL)
    page.locator('a.btn.btn-lg').click()
    expect(page).to_have_url(re.compile(r"/radiobutton"))

def test_page_switch_window(page):
    page.goto(PAGE_1_CDBD_URL)
    page.locator('a.btn.btn-lg').click()
    expect(page).to_have_url(re.compile(r"/switch-window"))

def test_page_complete_web_form(page):
    page.goto(PAGE_1_CDBD_URL)
    page.locator('a.btn.btn-lg').click()
    expect(page).to_have_url(re.compile(r"/form"))