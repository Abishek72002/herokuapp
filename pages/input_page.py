from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InputsPage:
    INPUT_PAGE=(By.LINK_TEXT,"Inputs")
    TEXT_MAIN_TEXT=(By.XPATH,"//div[@id='content']/descendant::div[2]/h3")
    TEXT_SUB_TEXT=(By.XPATH,"//div[@id='content']/descendant::div[3]/P")
    LINK_FOOTER_LINK=(By.LINK_TEXT,"Elemental Selenium")


    def __init__(self,driver):
        self.driver=driver
        self.wait = WebDriverWait(driver, 15)


    def enter_input_page(self):
        self.wait.until(EC.element_to_be_clickable(self.INPUT_PAGE)).click()


    def get_main_text(self):
        main_text=self.wait.until(EC.visibility_of_element_located(self.TEXT_MAIN_TEXT)).text
        return main_text


    def get_sub_text(self):
        sub_text=self.wait.until(EC.visibility_of_element_located(self.TEXT_SUB_TEXT)).text
        return sub_text


    def click_footer_link(self):
        self.wait.until(EC.element_to_be_clickable(self.LINK_FOOTER_LINK)).click()