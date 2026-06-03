import pytest
from selenium import webdriver
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class DropDownPage:
    DROPDOWN_PAGE=(By.LINK_TEXT,"Dropdown")
    DROPDOWN_SELECT=(By.ID,"dropdown")

    def __init__(self,driver):
        self.driver=driver
        self.wait = WebDriverWait(driver, 15)

    def open_dropdown_page(self):
        self.driver.find_element(*self.DROPDOWN_PAGE).click()


    def select_by_visible_text(self,selection):
        options=self.driver.find_element(*self.DROPDOWN_SELECT)
        option=Select(options)
        option.select_by_visible_text(selection)


    def currently_selected_option(self):
        options = self.driver.find_element(*self.DROPDOWN_SELECT)
        option = Select(options)
        selected_option = option.first_selected_option.text
        return selected_option