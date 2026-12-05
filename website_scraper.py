import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

product_data = []
for page in range(1, 51):
  if page==1:
    url="https://books.toscrape.com/"
  else:
    url=f"https://books.toscrape.com/catalogue/page-{page}.html"
  print("Currently scraping:", url)
  response=requests.get(url,timeout=20)
  response.raise_for_status()
  response.encoding="utf-8"
  print("Status:",response.status_code)
  soup=BeautifulSoup(response.text,"html.parser")
  print("Page title:",soup.title.text)

#find all book containers
  books= soup.find_all("article",class_="product_pod")
  print("Total books on this page:",len(books))

# Extract the first book
  for book in books:
     title = book.h3.a["title"]
     price = float(book.find("p", class_="price_color").text.replace("£",""))
     availability = book.find(
    	"p", class_="instock availability"
     ).get_text(strip=True)

#extract star rating
     rating = book.find("p", class_="star-rating")["class"][1]
# extract product url
     product_url = urljoin(url, book.h3.a["href"])
     product_data.append({
	 "Title":title,
          "Price":price,
	  "Availability":availability,
	  "Rating":rating,
	  "Product_URL":product_url,
          "Page":page
})
print("Total extracted:",len(product_data))
print(product_data[:3])
	
print("Book Title:",title)
print("Price:",price)
print("Availability:",availability)
