import time
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver import Keys
from selenium.webdriver import ActionChains

chrome_options = Options()
chrome_options.add_argument("--incognito")
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
chrome_options.add_experimental_option("useAutomationExtension", False)
driver = webdriver.Chrome(options=chrome_options)
driver.maximize_window()

mse=ActionChains(driver)
wait=WebDriverWait(driver,15)

# driver.get("https://the-internet.herokuapp.com/key_presses")
# target=wait.until(EC.element_to_be_clickable((By.ID,"target")))
# target.send_keys("A")
# result=wait.until(EC.presence_of_element_located((By.ID,"result"))).text
# final=result.split(":")[1].strip()
# assert final=="A"
#
# try:
#     assert final=="A"
#     print("Assert Pass")
# except AssertionError:
#     print("Assert fail")
#
# time.sleep(3)


# driver.get("https://the-internet.herokuapp.com/upload")
# driver.find_element(By.ID,"file-upload").send_keys("C:\\Users\\Abishek\\Downloads\\git-cheatsheet.pdf")
# driver.find_element(By.ID,"file-submit").click()
# time.sleep(3)

driver.get("https://the-internet.herokuapp.com/")
driver.find_element(By.LINK_TEXT,"File Upload").click()
driver.find_element(By.ID,"file-submit").click()
text=driver.find_element(By.XPATH,"//h1[text()='Internal Server Error']").text
print(text)
