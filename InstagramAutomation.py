from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.instagram.com/accounts/login/")
driver.maximize_window()
time.sleep(2)

login = driver.find_element(By.NAME, "username")
login.send_keys("bhomiaaa")
time.sleep(5)
login = driver.find_element(By.NAME, "password")
login.send_keys("2099cowarpaN")
time.sleep(5)
button_click=driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
button_click.click()
time.sleep(10)
profile = driver.find_element(By.CSS_SELECTOR, "a[href*='/bhomiaaa/']")
profile.click()
time.sleep(10)
driver.quit()
followers = driver.find_element


