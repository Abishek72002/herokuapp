from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains

class Hover:
    HOVER_PAGE=(By.LINK_TEXT,"Hovers")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.mse=ActionChains(driver)


    def open_hover_page(self):
        self.wait.until(EC.element_to_be_clickable(self.HOVER_PAGE)).click()


    def hover_over_user(self,index):
        users = self.wait.until(EC.visibility_of_all_elements_located((By.XPATH, "//div[@class='figure']")))
        target = users[index]
        self.mse.move_to_element(target).perform()


    def get_caption_text(self,index):
        users=self.wait.until(EC.visibility_of_all_elements_located((By.XPATH,"//div[@class='figure']")))
        target=users[index]
        user_caption=target.find_element(By.XPATH,".//div[@class='figcaption']/h5")
        self.wait.until(EC.visibility_of(user_caption))
        user_name=user_caption.text.split(':')[1].strip()
        return user_name