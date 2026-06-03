from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class LoginPage:
    LOGIN_PAGE=(By.LINK_TEXT,"Form Authentication")
    USERNAME_INPUT=(By.ID,"username")
    PASSWORD_INPUT=(By.ID,"password")
    SUBMIT_BUTTON=(By.XPATH,"//button[@type='submit']")
    LOGOUT_BUTTON=(By.XPATH,"//a[@class='button secondary radius']")
    SUCCESS_MESSAGE=(By.XPATH,"//div[@id='flash']")
    ERROR_MESSAGE=(By.XPATH,"//div[@class='flash error']")


    def __init__(self,driver):
        self.driver=driver
        self.wait = WebDriverWait(driver, 15)


    def enter_login_page(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_PAGE)).click()

    def enter_username(self,username):
        self.wait.until(EC.element_to_be_clickable(self.USERNAME_INPUT)).send_keys(username)

    def enter_password(self,password):
        self.wait.until(EC.element_to_be_clickable(self.PASSWORD_INPUT)).send_keys(password)

    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BUTTON)).click()

    def click_logout(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGOUT_BUTTON)).click()

    def get_success_message(self):
        message=self.wait.until(EC.visibility_of_element_located(self.SUCCESS_MESSAGE)).text
        clean_text =message.split('×')[0].strip()   
        return clean_text

    def get_password_error_message(self):
        message=self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE)).text
        clean_text = message.split('×')[0].strip()
        return clean_text

    def get_username_error_message(self):
        message = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE)).text
        clean_text = message.split('×')[0].strip()
        return clean_text