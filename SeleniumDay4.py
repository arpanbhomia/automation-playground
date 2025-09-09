import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


driver=webdriver.Chrome()
driver.get("https://testautomationpractice.blogspot.com")
driver.maximize_window()
driver.implicitly_wait(5)
alert1=driver.find_element(By.XPATH, "//button[text()='Simple Alert']")
alert1.click()
switchalert=driver.switch_to.alert
time.sleep(3)
switchalert.accept()
alert2=driver.find_element(By.XPATH, "//button[text()='Confirm Alert']")
alert2.click()
switchalert2=driver.switch_to.alert

