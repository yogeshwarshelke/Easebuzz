# Task 4 : Selenium with Pytest or Pytest Playwright automation

#       https://rahulshettyacademy.com/AutomationPractice/
      
# Select any elements and write Playwright code.


import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time


@pytest.fixture(scope="function", autouse=True)
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://rahulshettyacademy.com/AutomationPractice/")
    yield driver
    driver.quit()


def test_radio_button(driver):
    radio = driver.find_element(By.XPATH, "//input[@value='radio2']")
    radio.click()
    assert radio.is_selected()


def test_dropdown(driver):
    dropdown = Select(driver.find_element(By.ID, "dropdown-class-example"))
    dropdown.select_by_visible_text("Option2")

    selected = dropdown.first_selected_option.text
    assert selected == "Option2"


def test_checkbox(driver):
    checkbox = driver.find_element(By.ID, "checkBoxOption1")
    checkbox.click()
    assert checkbox.is_selected()


def test_alert(driver):
    input_box = driver.find_element(By.ID, "name")
    input_box.send_keys("Yogesh")

    alert_btn = driver.find_element(By.ID, "alertbtn")
    alert_btn.click()

    alert = driver.switch_to.alert
    assert "Yogesh" in alert.text
    alert.accept()