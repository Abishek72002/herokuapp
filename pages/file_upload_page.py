import time
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class FileUploadPage:
    FILE_UPLOAD_PAGE=(By.LINK_TEXT,"File Upload")
    FILE_CHOOSE_BUTTON=(By.ID,"file-upload")
    FILE_SUBMIT_BUTTON=(By.ID,"file-submit")
    ACKNOWLEDGE_MESSAGE_TEXT=(By.ID,"uploaded-files")
    UNSUCCESSFUL_MESSAGE_TEXT=(By.XPATH,"//h1[text()='Internal Server Error']")

    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(driver,15)

    def open_file_upload_page(self):
        self.wait.until(EC.element_to_be_clickable(self.FILE_UPLOAD_PAGE)).click()

    def uploading_file(self,upload_file):
        self.wait.until(EC.element_to_be_clickable(self.FILE_CHOOSE_BUTTON)).send_keys(upload_file)

    def hitting_submit(self):
        self.wait.until(EC.element_to_be_clickable(self.FILE_SUBMIT_BUTTON)).click()

    def get_acknowledge_text(self):
        acknowledge_txt=self.wait.until(EC.visibility_of_element_located(self.ACKNOWLEDGE_MESSAGE_TEXT)).text
        return acknowledge_txt

    def get_unsuccessful_text(self):
        unsuccessful_text=self.wait.until(EC.visibility_of_element_located(self.UNSUCCESSFUL_MESSAGE_TEXT)).text
        return unsuccessful_text