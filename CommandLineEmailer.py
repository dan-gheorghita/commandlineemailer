#Command Line Emailer
#After 6 days I did it
import sys, time
import GetCookies

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

#Store credentials in code | bad idea!
credentials = {'mail': 'bahoi43@protonmail.com', 'password': 'XW*a7?hyRb+;Ms|.&$ZCAcnuQ+_kq?'}

#At least 3 arguments, 1 for receiver mail, rest for the message
if len(sys.argv) < 2:
    raise Exception('Not enough arguments')
elif len(sys.argv) < 3:
    raise Exception('Not enough arguments')

#Start Firefox browser
browser = webdriver.Firefox()

browser.get('https://account.proton.me/mail')

#Nu a ajutat cu nimic ca am incarcat cookieuri dintr-un browser deja inregistrat
##for cookie in GetCookies.import_cookies():
##        browser.add_cookie(cookie)
##
##browser.get('https://account.proton.me/mail')
##
##print(browser.get_cookies())

#Enter credentials on login page
try:
    #Wait at least 10 seconds for element to appear
    email_element = WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.ID, "username"))
    )
    time.sleep(0.5) #crapa daca nu are print inainte

    email_element.send_keys(credentials['mail']) #crapa daca e cu ''

    password_element = browser.find_element(By.ID, "password")

    password_element.send_keys(credentials['password'])

    password_element.submit()
except Exception:
    raise Exception

#Press the new mail button
try:
    #Wait at least 21 seconds for element to appear
    new_email_button = WebDriverWait(browser, 21).until(
        EC.presence_of_element_located((By.XPATH,\
        "/html/body/div[1]/div[3]/div/div[2]/div/div[1]/div[2]/button"))
    )
    
    time.sleep(0.5) #crapa daca nu are print inainte

    new_email_button.click()
except Exception:
    raise Exception

#Write the email
try:
    #How to find an element that changes its attributes
    #Wait at least 25 seconds for element to appear
    sendto_element = WebDriverWait(browser, 25).until(
        EC.presence_of_element_located((By.CSS_SELECTOR ,\
        "*[id^='to-composer']"))
    )
    time.sleep(0.5) #crapa daca nu are print inainte

    sendto_element.send_keys(sys.argv[1]) #crapa daca e cu ''

    subject_element = browser.find_element(By.CSS_SELECTOR ,\
        "*[id^='subject-composer']")

    subject_element.send_keys("Python Script Test")

##    content_element = browser.find_element(By.XPATH ,\
##        "/html/body/div[1]/div/div[1]/div[1]")
##
##    content_element.click()

    #Enter the message without selecting by code
    subject_element.send_keys(Keys.TAB)
    
    action = ActionChains(browser)
    action.send_keys(' '.join(sys.argv[2:])).perform()

    #Send
    send_button = browser.find_element(By.CSS_SELECTOR ,\
        "button.button-group-item:nth-child(1)")

    send_button.click()
except Exception:
    raise Exception
finally:
    time.sleep(3)
    browser.quit()

