'''from selenium import webdriver
from lxml import etree

# tree = etree.parse("example.xml")

books = tree.xpath("//book")

title = tree.xpath("//*[@id="firstHeading"]/span")

authors = tree.xpath("")'''

from time import sleep
from selenium import webdriver

driver = webdriver.Chrome()

urls = 'https://ru.wikipedia.org/wiki/%D0%A7%D1%91%D1%80%D0%BD%D1%8B%D0%B9_%D1%8D%D0%BC%D1%83'
driver.get(urls)

ps = driver.find_elements('xpath','//p')
for p in ps:
    with open('wiki.txt', 'a', encoding='UTF-8') as f:
        f.write(p.text)