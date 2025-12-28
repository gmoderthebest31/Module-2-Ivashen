from selenium import webdriver
from time import sleep

driver = webdriver.Chrome()

urls = ['https://kinogo.media/films/']
#'https://learn.funcode.school/login'


for url in urls:
    driver.get(url)

'''log = driver.find_element('xpath','//*[@id="root"]/section/form/div/div[1]/div/input')
log.send_keys('divashen1')
password = driver.find_element('xpath','//*[@id="root"]/section/form/div/div/div[2]/div/input')
password.send_keys('3849')
rememb = driver.find_element('xpath','//*[@id="root"]/section/form/div/div/div[3]/label/span[1]').click'''


'''from selenium import webdriver
from lxml import etree

tree = etree.parse("example.xml")

films = tree.xpath("/html/body/div[3]/div[2]/div[2]/main/div[3]")'''