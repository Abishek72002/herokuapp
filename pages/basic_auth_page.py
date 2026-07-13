from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class BasicAuthPage:
    BASIC_AUTH_EMBEDDED_PAGE="https://admin:admin@the-internet.herokuapp.com/basic_auth"
    ACKNOWLEDGE_MESSAGE=(By.XPATH,"//div[@id='content']/div/p")

    def __init__(self,driver):
        self.driver=driver
        self.wait = WebDriverWait(driver, 15)


    def open_basic_auth_page(self):
        self.driver.get(self.BASIC_AUTH_EMBEDDED_PAGE)


    def get_acknowledge_message(self):
        ack_text=self.wait.until(EC.visibility_of_element_located(self.ACKNOWLEDGE_MESSAGE)).text
        return ack_text