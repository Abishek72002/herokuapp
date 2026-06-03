from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains


class Dragnddrop:

    DRAG_AND_DROP_PAGE=(By.LINK_TEXT,"Drag and Drop")
    COLUMN_A=(By.ID, "column-a")
    COLUMN_A_TEXT=(By.XPATH, "//div[@id='column-a']/header")
    COLUMN_B=(By.ID, "column-b")
    COLUMN_B_TEXT=(By.XPATH, "//div[@id='column-b']/header")

    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.mse=ActionChains(driver)


    def enter_drag_and_drop_page(self):
        self.wait.until(EC.element_to_be_clickable(self.DRAG_AND_DROP_PAGE)).click()


    def locate_a_and_b(self):
        self.a = self.wait.until(EC.element_to_be_clickable(self.COLUMN_A))
        self.b = self.wait.until(EC.element_to_be_clickable(self.COLUMN_B))


    def perform_drag_and_drop_a_to_b(self):
        self.mse.drag_and_drop(self.a, self.b).perform()


    def grb_text_from_columns(self):
        textA=self.wait.until(EC.visibility_of_element_located(self.COLUMN_A_TEXT)).text
        textB=self.wait.until(EC.visibility_of_element_located(self.COLUMN_B_TEXT)).text
        return (textA,textB)


    def perform_drag_and_drop_b_to_a(self):
        self.mse.drag_and_drop(self.b, self.a).perform()