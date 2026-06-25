from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SortTable:
    SORTED_TABLE_PAGE=(By.LINK_TEXT,"Sortable Data Tables")
    LAST_NAME_TEXT=(By.XPATH,"//table[@id='table1']/tbody/tr/td[1]")
    SORT_BUTTON=(By.XPATH,"//table[@id='table1']/thead/tr/th[1]")


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)


    def get_sort_table_page(self):
        self.wait.until(EC.element_to_be_clickable(self.SORTED_TABLE_PAGE)).click()


    def get_last_names(self):
        rows=self.wait.until(EC.visibility_of_all_elements_located(self.LAST_NAME_TEXT))
        return rows


    def adding_data_to_variable(self):
        rows=self.get_last_names()
        sort_rows = []
        for r in rows:
            sort_rows.append(r.text)
        return sort_rows


    def sorting_the_list_by_ourself(self):
        sort_rows=self.adding_data_to_variable()
        sorted_rows = sorted(sort_rows)
        return sorted_rows


    def click_sort_button(self):
        self.wait.until(EC.element_to_be_clickable(self.SORT_BUTTON)).click()