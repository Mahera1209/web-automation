
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from time import sleep

browser = webdriver.Chrome()

browser.get("https://youtube.com")
sleep(3)

# Search video
input_box = browser.find_element("name", "search_query")
input_box.send_keys("Python tutorials")
input_box.send_keys(Keys.ENTER)

sleep(5)

# Open first video result
first_video = browser.find_element(
    "xpath",
    '//*[@id="contents"]//a[@id="video-title"][1]'
)

first_video.click()

sleep(30)

browser.quit()