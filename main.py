import requests
import bs4
from pprint import pprint
import json

## Определяем список ключевых слов:
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

## Ваш код

response  = requests.get('https://habr.com/ru/articles/')
target = []

soup = bs4.BeautifulSoup(response.text, features='lxml')
articless = soup.select('article.tm-articles-list__item')
for article in articless:
    link = 'https://habr.com' + article.select_one('a.tm-title__link')['href']
    article_page = requests.get(link)
    soup_page = bs4.BeautifulSoup(article_page.text, features='lxml')
    title = soup_page.select_one('h1').text.strip()
    time = soup_page.select_one('time')['title']
    text = soup_page.select_one('div.tm-article-body').text.strip()
    for word in KEYWORDS:
        if (word in title) or (word in text):
            target.append({
                'link':link,
                'title':title,
                'time':time,
                'text':text
            })
with open ('articless.json', 'w', encoding='utf-8') as f:
    json.dump(target, f, ensure_ascii=False, indent=4)
print(len(target))