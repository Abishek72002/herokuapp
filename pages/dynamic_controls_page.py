from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class DynamicControls:

    DYNAMIC_CONTROLS_PAGE=(By.LINK_TEXT,"Dynamic Controls")
    REMOVE_ADD_BUTTON_CHECKBOX=(By.XPATH,"//form[@id='checkbox-example']/button")
    CHECKBOX_TEXT=(By.XPATH,"//form[@id='checkbox-example']/p")
    ENABLE_DISABLE_BUTTON_INPUT=(By.XPATH,"//form[@id='input-example']/button")
    INPUT_TEXT=(By.XPATH,"//form[@id='input-example']/p")


    def  __init__(self,driver):
        self.driver=driver
        self.wait = WebDriverWait(driver, 15)


    def open_dynamic_control_page(self):
        self.wait.until(EC.element_to_be_clickable(self.DYNAMIC_CONTROLS_PAGE)).click()


    def remove_and_add_checkbox_button(self):
        self.wait.until(EC.element_to_be_clickable(self.REMOVE_ADD_BUTTON_CHECKBOX)).click()


    def get_checkbox_text(self):
        checkbox_text=self.wait.until(EC.visibility_of_element_located(self.CHECKBOX_TEXT)).text
        return checkbox_text


    def enable_and_disable_input_button(self):
        self.wait.until(EC.element_to_be_clickable(self.ENABLE_DISABLE_BUTTON_INPUT)).click()


    def get_input_text(self):
        input_text=self.wait.until(EC.visibility_of_element_located(self.INPUT_TEXT)).text
        return input_text