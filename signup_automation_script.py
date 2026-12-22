import os
import time
import email
import re
import imaplib
import random
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from my_secret import GMAIL_LOGIN, GMAIL_APP_PASSWORD

Gmail_Login = GMAIL_LOGIN
App_Password = GMAIL_APP_PASSWORD

options = Options()
options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options = options)
driver.maximize_window()
driver.get("https://authorized-partner.vercel.app/")

ww = WebDriverWait(driver, 15)

time.sleep(2)


Gmail_Login = "stha.zuprem@gmail.com"

# DataUsed----------------------------------------
First_Name = "Suprem"
Last_Name = "Shrestha"
Email = f"stha.zuprem+{int(time.time())}@gmail.com"
App_Password = "oxrlkncswyfxpnyq"
Phone_number = "98" + str(random.randint(10000000, 99999999))
Password = "12345678!A"



#1st get started page part-------------------------------------------
get_started_button = driver.find_element(By.XPATH, "/html/body/div[4]/header/div[1]/div/a[2]/button")
get_started_button.click()

agree_terms_services_button = ww.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="remember"]')))
agree_terms_services_button.click()

time.sleep(2)
continue_button = driver.find_element(By.XPATH, "/html/body/div[4]/div[4]/div[3]/a/button")
continue_button.click()



# form fill part-------------------------------------------------


first_name = ww.until(EC.element_to_be_clickable((By.ID, "_r_0_-form-item")))
first_name.send_keys(First_Name)

last_name = ww.until(EC.element_to_be_clickable((By.ID, "_r_1_-form-item")))
last_name.send_keys(Last_Name)

user_email = ww.until(EC.element_to_be_clickable((By.ID, "_r_2_-form-item")))
user_email.send_keys(Email)

phone_number = ww.until(EC.element_to_be_clickable((By.ID, "_r_4_-form-item")))
phone_number.send_keys(Phone_number)

new_password = ww.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="_r_6_-form-item"]/input')))
new_password.send_keys(Password)

eye_button = driver.find_element(By.XPATH, '//*[@id="_r_6_-form-item"]/button')
eye_button.click()
time.sleep(1)

eye_button.click()
time.sleep(1)

confirm_password = ww.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="_r_7_-form-item"]/input')))
confirm_password.send_keys(Password)

confirm_password_eye_button = ww.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="_r_7_-form-item"]/button')))
confirm_password_eye_button.click()
time.sleep(1)
confirm_password_eye_button.click()
time.sleep(1)

next_button = driver.find_element(By.XPATH, "/html/body/div[4]/div[4]/div/div/div/div[2]/form/div[4]/button")
next_button.click()



# otp part------------------------------------------------------------------
otp = ""

for attempt in range(10):
    time.sleep(5)

    mail = imaplib.IMAP4_SSL("imap.gmail.com")
    mail.login(Gmail_Login, App_Password)
    mail.select("inbox")

    status, data = mail.search(None, '(UNSEEN FROM "no-reply@theauthorizedpartner.com")')
    mail_ids = data[0].split()

    if len(mail_ids) > 0:
        status, msg_data = mail.fetch(mail_ids[-1], "(RFC822)")
        msg = email.message_from_bytes(msg_data[0][1])

        body = ""
        if msg.is_multipart():
            for part in msg.walk():
                if part.get_content_type() in ("text/plain", "text/html"):
                    body = part.get_payload(decode=True).decode()
        else:
            body = msg.get_payload(decode=True).decode()
        text_only = re.sub(r"<[^>]+>", " ", body)  # remove all HTML tags
        print("Subject:", msg["Subject"])
        print(text_only)

        match = re.search(r"\b\d{6}\b", text_only)
        if match:
            otp = match.group()
            mail.logout()
            break

    mail.logout()

time.sleep(2)
otp_input = ww.until(EC.element_to_be_clickable((By.XPATH, "/html/body/div[4]/div[4]/div/div/div/div[2]/div/form/div[1]/div[2]/input")))
otp_input.send_keys(otp)

time.sleep(1)

verify_button = driver.find_element(By.XPATH, "/html/body/div[4]/div[4]/div/div/div/div[2]/div/form/div[2]/button")
verify_button.click()



# Agency details part------------------------------------------------------------------
agency_name = ww.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="_r_7u_-form-item"]' )))
agency_name.send_keys("Supreme Agency")

role_in_agency = ww.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="_r_7v_-form-item"]' )))
role_in_agency.send_keys("Administrator")

agency_email = ww.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="_r_80_-form-item"]' )))
agency_email.send_keys("supremeagency@gmail.com")

agency_website = ww.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="_r_81_-form-item"]' )))
agency_website.send_keys("www.supreme-agency.com")

agency_address = ww.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="_r_82_-form-item"]' )))
agency_address.send_keys("Kathmandu, Nepal")

agency_region_of_operation = ww.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[4]/div[4]/div/div/div/div[2]/form/div[3]/div[2]/button' )))
agency_region_of_operation.click()

search_box = ww.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="radix-_r_84_"]/div[1]/input')))
search_box.send_keys("Nepal")

nepal = ww.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="radix-_r_84_"]/div[2]/div/div/div')))
nepal.click()
agency_region_of_operation.click()
time.sleep(3)


next_button_for_agency = driver.find_element(By.XPATH, "/html/body/div[4]/div[4]/div/div/div/div[2]/form/div[4]/button[2]")
next_button_for_agency.click()




#Experience and performance metrics part--------------------------------------------------


years_of_experience = ww.until(EC.element_to_be_clickable((By.XPATH, "//button[@role='combobox'][.//span[normalize-space()='Select Your Experience Level']]")))
years_of_experience.click()

time.sleep(1)
ActionChains(driver).send_keys(Keys.ENTER).perform()

student_recruit = ww.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="_r_87_-form-item"]')))
student_recruit.send_keys("200")

focus_area = ww.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="_r_88_-form-item"]')))
focus_area.send_keys("UG to Canada")

success_metrics = ww.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="_r_89_-form-item"]')))
success_metrics.send_keys("90")

services_provided = ww.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="_r_8b_-form-item"]')))
services_provided.click()

time.sleep(2)
exp_metrics_next_button = ww.until(EC.element_to_be_clickable((By.XPATH, '/html/body/div[4]/div[4]/div/div/div/div[2]/form/div[4]/button[2]')))
exp_metrics_next_button.click()




#Business details part-------------------------------------------------------

business_resgistration_number = ww.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="_r_9d_-form-item"]')))
business_resgistration_number.send_keys("123456")

preferred_country = ww.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="_r_9e_-form-item"]/div/span' )))
preferred_country.click()

business_detail_search_box = ww.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="radix-_r_9f_"]/div[1]/input')))
business_detail_search_box.send_keys("Australia")

australia = ww.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="radix-_r_9f_"]/div[2]/div/div/div[1]/span')))
australia.click()

preferred_country_reclick=ww.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="_r_9e_-form-item"]')))
preferred_country_reclick.click()

preferred_institutes_types = ww.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="_r_9h_-form-item"]')))
preferred_institutes_types.click()

certification_detail_types = ww.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="_r_9l_-form-item"]')))
certification_detail_types.send_keys("ICEF Certified Education Agent")



# file attach------------------------------------------


FILE_NAME = "ErSuprem_Shrestha_resume(updated).pdf"
file_path = os.path.join(r"D:\Python_automation_QA\QA_Task_Vrit\dummy file", FILE_NAME)

file_input = ww.until(EC.presence_of_element_located((By.XPATH, "(//form//input[@type='file'])[1]")))
file_input.send_keys(file_path)

file_input_2 = ww.until(EC.presence_of_element_located((By.XPATH, "(//form//input[@type='file'])[2]")))
file_input_2.send_keys(file_path)

time.sleep(4)
submit_button = driver.find_element(By.XPATH, "/html/body/div[4]/div[4]/div/div/div/div[2]/form/div[4]/button[2]")
submit_button.click()