from selenium.webdriver.support.expected_conditions import alert_is_present
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains


class ContextMenu:
    CONTEXT_MENU_PAGE=(By.LINK_TEXT,"Context Menu")
    BOX_BUTTON=(By.ID,"hot-spot")


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.mse = ActionChains(driver)


    def opening_context_menu_page(self):
        self.wait.until(EC.element_to_be_clickable(self.CONTEXT_MENU_PAGE)).click()


    def clicking_context_box(self):
        element=self.wait.until(EC.element_to_be_clickable(self.BOX_BUTTON))
        self.mse.context_click(element).perform()


    def switching_to_alert_and_accepting(self):
        alert = self.driver.switch_to.alert
        alert_text=alert.text
        alert.accept()
        return alert_text