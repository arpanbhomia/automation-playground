from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

service_obj=Service("/Users/arpanbhomia/Desktop/chromedriver")
driver=webdriver.Chrome(service=service_obj)
driver.get("http://durgasoft.com/registration.asp")
driver.maximize_window()
print(driver.current_url)
print(driver.title) #it will capture the title of the website.
assert "DURGA SOFTWARE SOLUTION" in driver.title #check whether 'durga software solution' is in the title.
driver.back()
time.sleep(3)
driver.forward()
time.sleep(3)
driver.refresh()
# driver.find_element(By.XPATH,"//input[@id='name']").send_keys("Arpan Bhomia")
# driver.find_element(By.ID, "name").send_keys("Arpan Bhomia")
#driver.find_element(By.NAME,"name").send_keys("Jitha")
driver.find_element(By.CSS_SELECTOR,"#name").send_keys("Arpan Bhomia")
time.sleep(3)
ph_no=5162343590
driver.find_element(By.XPATH,"//input[@id='ph_no']").send_keys(ph_no)
time.sleep(3)
driver.find_element(By.XPATH,"//input[@id='email']").send_keys("arpanbhomia3@icloud.com")
time.sleep(3)
#The double slash symbol is for "ID", if you are going class name you need to give .
driver.find_element(By.XPATH,"//input[@value='Employed']").click()
time.sleep(3)
driver.find_element(By.XPATH,"//input[@value='CORE_JAVA']").click()
driver.find_element(By.XPATH,"//input[@value='SPRING']").click()
driver.find_element(By.XPATH,"//input[@name='date']").send_keys("08/25/2025")

time.sleep(3)
# driver.find_element(By.LINK_TEXT,"Academic Projects").click()
# time.sleep(3)
time.sleep(2)
# aboutus_link = driver.find_element(By.XPATH,"/html/body/table/tbody/tr/td[2]/table/tbody/tr/td[2]/table/tbody/tr[2]/td/table[1]/tbody/tr/td[1]/table/tbody/tr[1]/td/table/tbody/tr[2]/td/a") #capturing elemenet without text.
# print(aboutus_link.text)
driver.find_element(By.XPATH,"//a[text()='Academic Projects']").click()
time.sleep(3)


#locators: 8 locators
#name
#ID = 'name'
#class_name
#tag_name
#link_text
#partial_link_text
#xpath = //input[@id='name']
#css_selector

#methods
# driver.get - Used to launch the particular website - there is difference between get and navigate
# driver.navigate - Does the same thing as driver.get but will not check if all the elements are loaded. Unlike driver.get that will make sure all the elements are loaded.
# driver.maximize_window() - maximizes the screen of the browser where the automation is running.
# driver.current_url() - will the check the URL that is being used.
# driver.forward() - goes forward on the next page.