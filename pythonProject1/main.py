from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

link = "http://testing.bsuir.by/calculatormenu/"

try:
    browser = webdriver.Chrome()
    browser.get(link)
    browser.implicitly_wait(5)

    header = browser.find_element(By.CSS_SELECTOR, ".header h3")
    print(header.text)

    author = browser.find_element(By.CSS_SELECTOR, ".header h5")
    print(author.text)

    day_select = Select(browser.find_element(By.ID, "day-of-week"))
    day_select.select_by_value("3")
    print(day_select.first_selected_option.text)

    order_button = browser.find_element(By.CSS_SELECTOR, "input[name='order-button']")
    print(order_button.get_attribute("value"))

    dishes = browser.find_elements(By.CSS_SELECTOR, "#day-container-3 .dish-container")
    print(len(dishes))

    print("\nТесты выполнены успешно!")

finally:
    time.sleep(3)
    browser.quit()