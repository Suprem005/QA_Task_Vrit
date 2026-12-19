import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = Options()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options = options)
driver.maximize_window()
driver.get("https://authorized-partner.vercel.app/")

ww = WebDriverWait(driver, 15)

time.sleep(2)

# DataUsed
First_Name = "Suprem"
Last_Name = "Shrestha"
Email = "stha.zuprem@gmail.com"
Phone_number = "9841079523"
Password = "12345678!A"

get_started_button = driver.find_element(By.XPATH, "/html/body/div[4]/header/div[1]/div/a[2]/button")
get_started_button.click()

agree_terms_services_button = ww.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="remember"]')))
agree_terms_services_button.click()

time.sleep(2)
continue_button = driver.find_element(By.XPATH, "/html/body/div[4]/div[4]/div[3]/a/button")
continue_button.click()

first_name = ww.until(EC.element_to_be_clickable((By.ID, "_r_0_-form-item")))
first_name.send_keys(First_Name)

time.sleep(2)
last_name = ww.until(EC.element_to_be_clickable((By.ID, "_r_1_-form-item")))
last_name.send_keys(Last_Name)

time.sleep(2)
email = ww.until(EC.element_to_be_clickable((By.ID, "_r_2_-form-item")))
email.send_keys(Email)

time.sleep(2)
phone_number = ww.until(EC.element_to_be_clickable((By.ID, "_r_4_-form-item")))
phone_number.send_keys(Phone_number)

time.sleep(2)
new_password = ww.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="_r_6_-form-item"]/input')))
new_password.send_keys(Password)
time.sleep(2)
eye_button = driver.find_element(By.XPATH, '//*[@id="_r_6_-form-item"]/button')
eye_button.click()
time.sleep(2)

eye_button.click()

time.sleep(2)

confirm_password = ww.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="_r_7_-form-item"]/input')))
confirm_password.send_keys(Password)
time.sleep(2)
confirm_password_eye_button = ww.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="_r_7_-form-item"]/button')))
confirm_password_eye_button.click()
time.sleep(2)
confirm_password_eye_button.click()
time.sleep(2)

next_button = driver.find_element(By.XPATH, "/html/body/div[4]/div[4]/div/div/div/div[2]/form/div[4]/button")
next_button.click()
