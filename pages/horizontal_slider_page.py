from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains

class HorizontalSlider:
    HORIZONTAL_SLIDER_PAGE=(By.LINK_TEXT,"Horizontal Slider")
    HORIZONTAL_POINTER=(By.XPATH,"//div[@class='sliderContainer']/input")
    RANGE_VALUE=(By.ID,"range")


    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.mse=ActionChains(driver)


    def enter_horizontal_slider_page(self):
        self.wait.until(EC.element_to_be_clickable(self.HORIZONTAL_SLIDER_PAGE)).click()


    def move_slider(self,input_value):
        pointer=self.wait.until(EC.element_to_be_clickable(self.HORIZONTAL_POINTER))
        self.mse.drag_and_drop_by_offset(pointer,input_value,0).perform()

    def get_range_value(self):
        range_text=self.wait.until(EC.visibility_of_element_located(self.RANGE_VALUE)).text
        return range_text