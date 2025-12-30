import os
from bs4 import BeautifulSoup
import pandas as pd

data_dir = "data"
dataList={"title":[], "price":[]}
for f in os.listdir(data_dir):
    file_path = os.path.join(data_dir, f)
    with open(file_path, encoding="utf-8") as file_content:
        html_doc = file_content.read()
        soup = BeautifulSoup(html_doc, "html.parser")
        title_div = soup.find("div", class_="s-card__title")
        title_text = title_div.span.text.strip()
        dataList["title"].append(title_text)
        print(title_text)
        # priceDiv1= soup.find("div", class_="su-styled-text primary bold large-1 s-card__price" )
        # price1=priceDiv1.span.text
        # print(print1)

        # price_span = soup.find("span", class_="s-card__price")
        # price_text = price_span.text
        # print(price_text)
        price_spans = soup.find_all("span", class_="s-card__price")
        prices = [p.text.strip() for p in price_spans if p.text.strip() != "to"]
        dataList["price"].append(prices)
        print(prices)


l=pd.DataFrame(data=dataList)
l.to_csv("csvFile.csv")



            
        
