from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class AlertPage:

    ALERT_PAGE=(By.LINK_TEXT,"JavaScript Alerts")
    JS_ALERT=(By.XPATH,"//button[text()='Click for JS Alert']")
    JS_CONFIRM=(By.XPATH,"//button[text()='Click for JS Confirm']")
    JS_PROMPT=(By.XPATH,"//button[text()='Click for JS Prompt']")
    RESULT_TEXT=(By.XPATH,"//p[@id='result']")


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)


    def open_alert_page(self):
        self.wait.until(EC.element_to_be_clickable(self.ALERT_PAGE)).click()


    def click_js_alert(self):
        self.wait.until(EC.element_to_be_clickable(self.JS_ALERT)).click()


    def accept_alert(self):
        self.wait.until(EC.alert_is_present())
        alert = self.driver.switch_to.alert
        alert.accept()


    def click_js_confirm(self):
        self.wait.until(EC.element_to_be_clickable(self.JS_CONFIRM)).click()


    def dismiss_alert(self):
        self.wait.until(EC.alert_is_present())
        alert = self.driver.switch_to.alert
        alert.dismiss()


    def click_js_prompt(self):
        self.wait.until(EC.element_to_be_clickable(self.JS_PROMPT)).click()


    def send_keys_to_alert(self,alert_value):
        self.wait.until(EC.alert_is_present())
        alert = self.driver.switch_to.alert
        alert.send_keys(alert_value)
        alert.accept()


    def get_result_text(self):
        result=self.wait.until(EC.visibility_of_element_located(self.RESULT_TEXT)).text
        return result