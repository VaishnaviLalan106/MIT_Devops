from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

print("Starting Test..")

driver = webdriver.Chrome()

print("Opening Google..")
driver.get("https://www.google.com")

print("Locating Search Box..")
search= driver.find_element(By.NAME, "q")

print("Typing MIT College..")
search.send_keys("MIT College")
search.send_keys(Keys.RETURN)

print("Search executed succesfully!")

input("Press Enter to close the browser")

print("Closing Browser...")
driver.quit()

print("Test Completed!")

