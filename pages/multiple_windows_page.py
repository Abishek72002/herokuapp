from os import supports_effective_ids
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class MultipleWindows:
    MULTIPLE_WINDOWS_PAGE=(By.LINK_TEXT,"Multiple Windows")
    NEW_TAB_OPENER_BUTTON=(By.LINK_TEXT,"Click Here")
    PARENT_WINDOW_TEXT=(By.XPATH,"//div[@class='example']/h3")
    NEW_WINDOW_TEXT=(By.XPATH,"//h3[text()='New Window']")


    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)


    def enter_multiple_windows_page(self):
        self.wait.until(EC.element_to_be_clickable(self.MULTIPLE_WINDOWS_PAGE)).click()


    def getting_parent_window_text(self):
        text=self.wait.until(EC.visibility_of_element_located(self.PARENT_WINDOW_TEXT)).text
        return text


    def opening_new_window(self):
        self.wait.until(EC.element_to_be_clickable(self.NEW_TAB_OPENER_BUTTON)).click()


    def getting_child_window_text(self):
        text=self.wait.until(EC.visibility_of_element_located(self.NEW_WINDOW_TEXT)).text
        return text


    def storing_window_handle_to_variable(self):
        browserIDs=self.driver.window_handles
        return browserIDs


    def switching_to_parent_window(self,parent_handle):
        self.driver.switch_to.window(parent_handle)


    def switching_to_child_window(self, parent_handle):
        all_handles=self.storing_window_handle_to_variable()
        for handle in all_handles:
            if handle != parent_handle:
                self.driver.switch_to.window(handle)