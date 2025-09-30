import requests
from bs4 import BeautifulSoup
import csv
from urllib.parse import urljoin
books_list = []
url = 'http://books.toscrape.com'
word_to_num = {'One': 1,
               'Two': 2    ,
               'Three': 3,
               'Four': 4     ,
               'Five': 5}

while True:
    response = requests.get(url)
    response.encoding = 'utf-8'
    soup = BeautifulSoup(response.text, 'html.parser')
    books = soup.find_all('article', class_="product_pod")
    
    for i in books:
        name = i.h3.find('a')['title']
        link = i.h3.find('a')['href']
        price = i.find('p', class_='price_color' ).text
        stars = i.find('p', class_="star-rating")
        
        book_url = urljoin(url, link)
        
        book_response = requests.get(book_url)
        book_response.encoding = 'utf-8'
        book_soup = BeautifulSoup(book_response.text, 'html.parser')
        books_soup = book_soup.find('div', class_="page_inner")
        
        
        img_tag = book_soup.find('img')
        image = urljoin(book_url, img_tag['src'])
        
        
        breadcrumb = book_soup.select('ul.breadcrumb li')
        if len(breadcrumb) > 2:
            category = breadcrumb[2].text.strip()
        else:
            category = 'Unknown'

        availability_tag = book_soup.select_one('table.table.table-striped tr:nth-child(6) td')

        if availability_tag:
            availability = availability_tag.text.strip()
        else:
           availability = 'Unknown'
            
        books_list.append({'Name': name,
                           'Price': price,
                           'Amount of Stars': f'"{word_to_num.get(stars["class"][1], 0)}/5"',
                           "Link": book_url,
                           'Availability': availability,
                            'Category': category,
                            'Image': image
                           })

    next_btn = soup.find('li', class_='next')
    
    if next_btn:
        next_href = next_btn.find('a')['href']
        url = urljoin(url, next_href)
    else:
        print('All books have been parsed')
        break
    
fieldnames = ['Name', 'Price', 'Amount of Stars', 'Link', 'Availability', 'Category', 'Image']

with open('books1.csv', 'w', encoding='utf-8', newline='') as file:
    writer= csv.DictWriter(file, fieldnames=fieldnames, delimiter=';')
    writer.writeheader()
    writer.writerows(books_list)

print('Program was finished')