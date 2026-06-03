import time
from selenium import webdriver
from selenium.webdriver.support.select import Select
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

driver.get("https://the-internet.herokuapp.com/login")
wait.until(EC.element_to_be_clickable((By.ID,"username"))).send_keys("tomsmith")
wait.until(EC.element_to_be_clickable((By.ID,"password"))).send_keys("SuperSecretPassword!")
wait.until(EC.element_to_be_clickable((By.XPATH,"//button[@type='submit']"))).click()
wait.until(EC.element_to_be_clickable((By.XPATH,"//i[@class='icon-2x icon-signout']"))).click()

time.sleep(3)