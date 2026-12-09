from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class ForgetPasswordPage:
    FORGET_PASSWORD_PAGE=(By.LINK_TEXT,"Forgot Password")
    EMAIL_INPUT=(By.ID,"email")
    SUBMIT_BUTTON=(By.ID,"form_submit")
    ERROR_TEXT=(By.XPATH, "//div[@id='content']")

    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(driver,15)


    def enter_forget_password_page(self):
        self.wait.until(EC.element_to_be_clickable(self.FORGET_PASSWORD_PAGE)).click()

    def enter_emailID(self, emailID):
        self.wait.until(EC.element_to_be_clickable(self.EMAIL_INPUT)).send_keys(emailID)

    def click_submit(self):
        self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON)).click()

    def getting_text(self):
        self.wait.until(EC.url_contains("email_sent"))
        error_text=self.wait.until(EC.visibility_of_element_located(self.ERROR_TEXT)).text
        return error_text