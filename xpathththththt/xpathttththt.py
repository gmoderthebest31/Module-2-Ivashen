from selenium import webdriver
from time import sleep
import pickle
from operator import itemgetter

driver = webdriver.Chrome()

url = 'https://www.youtube.com/@algoritmikakz/videos'
driver.get(url)

meta_info_len = 0
xpath = '//*[@id="page-manager"]/ytd-browser[1]//div[@id="meta"]'

meta_info = driver.find_elements('xpath', xpath)

while meta_info_len != len(meta_info):
    meta_info_len = len(meta_info)
    driver.find_element('xpath', '/html/body').send_keys(Keys.CONTROL + Keys.END)
    
    sleep(3)
    meta_info = driver.find_elements('xpath', xpath)

lst = []
for info in meta_info:
    lst.append(info.text)
    
with open ('data.pickle', 'wb') as f:
    # data = pickle.load(f)
    data = pickle.dump(lst)
    end_data = []
    view_count = 0
    for text in data[1:]:
        title, views, _ = text.split('\n')
        number = views.split(' ')[0]
        if 'тыс' in views:
            views = int(float(number.replace(',', '.')) * 1000)
        else:
            views = int(number)
        view_count += views
        end_data.append([title, views])
file_data = '\n'.join([i[0] + ' | ' + str(i[1]) for i in end_data])
with aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa