from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DynamicLoading:

    DYNAMIC_LOADING_PAGE=(By.LINK_TEXT,"Dynamic Loading")
    DYNAMIC_LOAD_ONE=(By.PARTIAL_LINK_TEXT,"Example 1")
    DYNAMIC_LOAD_TWO=(By.PARTIAL_LINK_TEXT,"Example 2")
    START_BUTTON=(By.XPATH,"//div[@id='start']/button")
    FINISH_TEXT=(By.XPATH,"//div[@id='finish']/h4")


    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)


    def opening_dynamic_loading_page(self):
        self.wait.until(EC.element_to_be_clickable(self.DYNAMIC_LOADING_PAGE)).click()


    def opening_dynamic_load(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()


    def hitting_start_button(self):
        self.wait.until(EC.element_to_be_clickable(self.START_BUTTON)).click()


    def getting_finish_text(self):
        text=self.wait.until(EC.visibility_of_element_located(self.FINISH_TEXT)).text
        return text