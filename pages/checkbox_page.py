import pytest
from selenium import webdriver
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class CheckboxPage:
    CHECKBOX_PAGE=(By.LINK_TEXT,"Checkboxes")
    CHECKBOX_1=(By.XPATH,"//form[@id='checkboxes']/input[1]")
    CHECKBOX_2 = (By.XPATH, "//form[@id='checkboxes']/input[2]")

    def __init__(self,driver):
        self.driver=driver
        self.wait = WebDriverWait(driver, 15)

    def open_checkbox_page(self):
        self.wait.until(EC.element_to_be_clickable(self.CHECKBOX_PAGE)).click()

    def click_checkbox1(self):
        self.wait.until(EC.element_to_be_clickable(self.CHECKBOX_1)).click()

    def click_checkbox2(self):
        self.wait.until(EC.element_to_be_clickable(self.CHECKBOX_2)).click()

    def checkbox_selected_or_not(self):
        checkbox1=self.driver.find_element(*self.CHECKBOX_1)
        checkbox2=self.driver.find_element(*self.CHECKBOX_2)
        return {"checkbox_1":checkbox1.is_selected(),"checkbox_2":checkbox2.is_selected()}