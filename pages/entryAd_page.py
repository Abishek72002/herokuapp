from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class AdPage:
    ENTRY_AD_PAGE=(By.LINK_TEXT,"Entry Ad")
    CLOSE_BUTTON=(By.XPATH,"//div[@class='modal-footer']/p")


    def __init__(self,driver):
        self.driver=driver
        self.wait = WebDriverWait(driver, 15)


    def open_entry_ad_page(self):
        self.wait.until(EC.element_to_be_clickable(self.ENTRY_AD_PAGE)).click()


    def close_ad_page(self):
        self.wait.until(EC.element_to_be_clickable(self.CLOSE_BUTTON)).click()