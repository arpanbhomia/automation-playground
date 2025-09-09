from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
import time

# driver=webdriver.Safari() #to run automation in safari browser.
# driver.maximize_window()
# driver.get("https://amazon.com/")
#
# try:
#     driver.find_element(By.ID, "sp-cc-aceept").click()
# except NoSuchElementException:
#     pass
#
#
# search_box = WebDriverWait(driver, 10).until(
#     EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text'][id='twotabsearchtextbox']"))
# )
# search_box.send_keys("Pentonic Pension",Keys.ENTER)
#
# first_result = driver.find_element(By.XPATH,"//h2[@aria-label=\"Gel Pens, 24 Count, Mixed Pack (12 Assorted Color Pens, 12 Glitter Pens), Medium & Fine Point, Smooth Writing For Journaling (1002355)\"]")
# first_result.click()
# # first_result = WebDriverWait(driver, 10).until(
# #     EC.element_to_be_clickable((By.CSS_SELECTOR, "h2 a"))
# # )
# # first_result.click()
#
#
#
# buy_now = WebDriverWait(driver, 15).until(
#     EC.presence_of_element_located((By.ID, "buy-now-button"))
# )
#
# buy_now.click()
#
# time.sleep(5)
# driver.quit()
