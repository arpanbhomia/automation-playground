# #Selenium - Waits, Handling - Links
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# import time
# service_obj=Service("/Users/arpanbhomia/Desktop/chromedriver")
# driver=webdriver.Chrome(service=service_obj)
# driver.get("http://durgasoft.com/registration.asp")
# driver.maximize_window()
# driver.implicitly_wait(5)
# driver.find_element(By.ID,"name").send_keys("Arpan")
# driver.find_element(By.XPATH,"ph_no").send_keys("234234234")
# driver.find_element(By.TAG_NAME,"hfasdlfh")
# links=driver.find_elements(By.TAG_NAME,"a") #used to find multiple links.
# print(type(list))
# for i in links:
#     print(i.text)

#after running this code, this only gives you the text of the links, we got this using the 'a' tags on line number 9.

