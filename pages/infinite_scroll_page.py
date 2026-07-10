from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class InfiniteScroll:
    INFINITE_SCROLL_PAGE=(By.LINK_TEXT,"Infinite Scroll")
    ELEMENTS=(By.XPATH,"//div[@class='jscroll-added']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open_infinite_scroll_page(self):
        self.wait.until(EC.element_to_be_clickable(self.INFINITE_SCROLL_PAGE)).click()


    def get_elements_count(self):
        raw_elements=self.wait.until(EC.visibility_of_all_elements_located(self.ELEMENTS))
        elements=len(raw_elements)
        return elements


    def scroll_to_bottom(self):
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")