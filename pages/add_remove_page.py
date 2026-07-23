from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class AddRemoveButton:
    ADD_AND_REMOVE_PAGE=(By.LINK_TEXT,"Add/Remove Elements")
    ADD = (By.XPATH, "//button[@onclick='addElement()']")
    DELETE = (By.XPATH, "//button[@class='added-manually']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)


    def open_add_and_remove_page(self):
        self.wait.until(EC.element_to_be_clickable(self.ADD_AND_REMOVE_PAGE)).click()


    def adding_delete_button(self):
        delete_buttons = 0
        while delete_buttons < 10:
            self.wait.until(EC.element_to_be_clickable(self.ADD)).click()
            current_buttons = self.wait.until(EC.visibility_of_all_elements_located(self.DELETE))
            cb = (len(current_buttons))
            delete_buttons = cb


    def removing_delete_button(self):
        while True:
            delete_buttons = self.driver.find_elements(By.XPATH, "//button[@class='added-manually']")
            if not delete_buttons:
                break
            self.wait.until(EC.element_to_be_clickable((By.XPATH, "(//button[@class='added-manually'])[1]"))).click()


    def get_delete_button_count(self):
        current_buttons = self.driver.find_elements(By.XPATH, "//button[@class='added-manually']")
        cb = len(current_buttons)
        return cb