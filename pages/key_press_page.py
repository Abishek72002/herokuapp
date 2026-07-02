from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.expected_conditions import alert_is_present
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains


class KeyPress:
        KEY_PRESS_PAGE=(By.LINK_TEXT,"Key Presses")
        TARGET_INPUT=(By.ID,"target")
        ACKNOWLEDGE_MESSAGE=(By.ID,"result")


        def __init__(self, driver):
            self.driver = driver
            self.wait = WebDriverWait(driver, 15)


        def opening_key_press_page(self):
            self.wait.until(EC.element_to_be_clickable(self.KEY_PRESS_PAGE)).click()


        def giving_input(self, key_to_press):
            target=self.wait.until(EC.element_to_be_clickable(self.TARGET_INPUT))
            target.click()
            target.send_keys(key_to_press)


        def getting_acknowledgement_text(self):
            text=self.wait.until(EC.visibility_of_element_located(self.ACKNOWLEDGE_MESSAGE)).text
            splitting_text=text.split(":")
            clean_text=splitting_text[1].strip()
            return clean_text