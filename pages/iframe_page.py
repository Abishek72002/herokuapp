from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class IframePage:
    IFRAME_MAIN_PAGE=(By.LINK_TEXT,"Frames")
    IFRAME_PAGE=(By.LINK_TEXT,"iFrame")
    NESTED_FRAME_PAGE=(By.LINK_TEXT,"Nested Frames")
    IFRAME_TEXT=(By.XPATH,"//body[@id='tinymce']/p")
    FRAME_BOX="mce_0_ifr"
    NESTED_FRAME_TOP="frame-top"
    NESTED_FRAME_LEFT="frame-left"
    NESTED_FRAME_MIDDLE="frame-middle"
    NESTED_FRAME_RIGHT="frame-right"
    NESTED_FRAME_BOTTOM="frame-bottom"
    NESTED_FRAME_LEFT_TEXT=(By.TAG_NAME,"body")
    NESTED_FRAME_MIDDLE_TEXT=(By.TAG_NAME,"body")
    NESTED_FRAME_RIGHT_TEXT=(By.TAG_NAME,"body")
    NESTED_FRAME_BOTTOM_TEXT=(By.TAG_NAME, "body")


    def __init__(self,driver):
        self.driver=driver
        self.wait = WebDriverWait(driver, 15)


    def open_iframe_main_page(self):
        self.wait.until(EC.element_to_be_clickable(self.IFRAME_MAIN_PAGE)).click()


    def open_iframe_page(self):
        self.wait.until(EC.element_to_be_clickable(self.IFRAME_PAGE)).click()


    def switch_to_iframe(self):
        self.driver.switch_to.frame(self.FRAME_BOX)


    def get_iframe_text(self):
        text=self.wait.until(EC.visibility_of_element_located(self.IFRAME_TEXT)).text
        return text


    def open_nested_frame_page(self):
        self.wait.until(EC.element_to_be_clickable(self.NESTED_FRAME_PAGE)).click()


    def switch_to_top_frame(self):
        self.driver.switch_to.frame(self.NESTED_FRAME_TOP)


    def switch_to_left_frame(self):
        self.driver.switch_to.frame(self.NESTED_FRAME_LEFT)


    def switch_to_middle_frame(self):
        self.driver.switch_to.frame(self.NESTED_FRAME_MIDDLE)


    def switch_to_right_frame(self):
        self.driver.switch_to.frame(self.NESTED_FRAME_RIGHT)


    def switch_to_bottom_frame(self):
        self.driver.switch_to.frame(self.NESTED_FRAME_BOTTOM)


    def get_left_frame_text(self):
        text=self.wait.until(EC.visibility_of_element_located(self.NESTED_FRAME_LEFT_TEXT)).text
        return text


    def get_middle_frame_text(self):
        text=self.wait.until(EC.visibility_of_element_located(self.NESTED_FRAME_MIDDLE_TEXT)).text
        return text


    def get_right_frame_text(self):
        text=self.wait.until(EC.visibility_of_element_located(self.NESTED_FRAME_RIGHT_TEXT)).text
        return text


    def get_bottom_frame_text(self):
        text = self.wait.until(EC.visibility_of_element_located(self.NESTED_FRAME_BOTTOM_TEXT)).text
        return text