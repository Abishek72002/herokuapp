from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class Dynamicpage:

    LOADING_PAGE=(By.LINK_TEXT,"Dynamic Loading")
    EXAMPLE_1=(By.XPATH,"//a[text()='Example 1: Element on page that is hidden']")
    START_BUTTON=(By.XPATH,"//div[@id='start']/button")
    LOADER=(By.ID,"loading")
    FINISH_TEXT=(By.XPATH,"//div[@id='finish']/h4")


    def __init__(self,driver):
        self.driver=driver
        self.wait = WebDriverWait(driver, 15)


    def open_dynamic_page(self):
        self.wait.until(EC.element_to_be_clickable(self.LOADING_PAGE)).click()


    def click_example1(self):
        self.wait.until(EC.element_to_be_clickable(self.EXAMPLE_1)).click()


    def click_start(self):
        self.wait.until(EC.element_to_be_clickable(self.START_BUTTON)).click()


    def wait_for_loading_to_finish(self):
        self.wait.until(EC.invisibility_of_element(self.LOADER))


    def get_finish_text(self):
        f_wait = WebDriverWait(self.driver, 15, poll_frequency=2)
        finish_text = f_wait.until(
            EC.visibility_of_element_located(self.FINISH_TEXT)
        ).text
        return finish_text