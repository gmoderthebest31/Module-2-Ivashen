from time import sleep
from selenium import webdriver
driver = webdriver.Chrome()
"""url = 'https://random-d.uk/'
driver.get(url)"""
"""
urls = ['https://random-d.uk/', 'https://www.youtube.com/', 'https://mprep.info/gpu/', 'https://antooooooooooooooooon.com/']

for url in urls:
    try:
       driver.get(url)

    except:
        print('Error!')"""

url1 = ['https://learn.algoritmika.org/login?lang=ru-RU&ysclid=mivq0k0ktg461083369']
for url in url1:
    driver.get(url)
    driver.refresh()
    driver.get_screenshot_as_file('image.png')/driver.save_screenshot('image.png')
    driver.forward()
    driver.back()
    driver.close()
    driver.quit()