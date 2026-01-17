"""
This file contains the definitions for the Scraper class as well as its child
classes. 
"""


from abc import abstractmethod
import json
import os, json
from pydoc import text
import time
from src.config import config
import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Iterable
from urllib.parse import urljoin


class Scraper:
    """
        A Scraper scrapes through a website and saves the required data as JSON
        files.

        Attributes
        ----------
        base_url : str
            The base URL to be scraped without additional endpoints.

        Methods
        ----------
        run()
            Scrapes through a website and saves the required data as a single 
            JSON file under the data/raw/ directory.
        scrape()
            Scrapes through various pages of a website and generates the result
            as a list of dicts.
        save()
            Saves the scraped data as a JSON file under the data/raw/
            directory.
    """
    
    def __init__(self, base_url: str) -> None:
        """
            Instantiates a Scraper object.
        """
        self.base_url = base_url

    def run(self) -> None:
        """
            Scrapes through a website and saves the required data as a JSON
            file under the data/raw/ directory.
        """
        scraped_data = self.scrape()
        self.save(scraped_data)

    @abstractmethod
    def scrape(self) -> Iterable[dict]: #list[dict]
        """
            Scrapes through various pages of a website and generates the result
            as a list of dicts.
        """
    
    def save(self, data: Iterable[dict]) -> None: #list[dict]
        """
            Saves the scraped data as a JSON file under the data/raw/
            directory.
        """
        with open('{}/data.json'.format(config['RAW_DIRECTORY']), 'w') as fp:
            # json.dump(data, fp) #list[dict]
            
            for rec in data:
                # print(type(data),data)
                # print(type(rec),rec)
                # time.sleep(10)
                if rec is None:
                    continue
                fp.write(json.dumps(rec, ensure_ascii=False) + "\n")


class BookScraper(Scraper):
    """
        A BookScraper is a child of Scraper that scrapes data of all the books
        listed on http://books.toscrape.com.
    """
    def extract_book_links(self, text: str) -> List[str]:
        soup = BeautifulSoup(text, "html.parser")
        book_links = []

        for h3 in soup.find_all("h3"):
            a_tag = h3.find("a")
            href = a_tag["href"]

        for h3 in soup.find_all("h3"):
            href = h3.find("a")["href"]
            full_url = urljoin(self.base_url + "/catalogue/", href)
            book_links.append(full_url)

        return book_links

    def get_product_info(self, text: str) -> Dict:
        soup = BeautifulSoup(text, "html.parser")
        table = soup.find("table", class_="table table-striped")
        if table is None:
            print(soup.title)
            return None 
        product_info = {
            row.th.text: row.td.text
            for row in table.find_all("tr")
        }
        rating = soup.find("p", class_="star-rating")["class"][1]
        title = soup.find("h1").text
        desc_tag = soup.select_one("#product_description ~ p")
        description = desc_tag.text if desc_tag else ""
        return {
            "UPC": product_info["UPC"],
            "Product Type": product_info["Product Type"],
            "Price (excl. tax)": product_info["Price (excl. tax)"],
            "Price (incl. tax)": product_info["Price (incl. tax)"],
            "Tax": product_info["Tax"],
            "Availability": product_info["Availability"],
            "Number of reviews": product_info["Number of reviews"],
            "Description": description,
            "Rating": rating,
            "Title": title,
        }
    
    def scrape(self) -> Iterable[dict]: #list[dict]
        # books = []
        HEADERS = {  "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X)"  }
        for page in range(1, 51):
            url = f"{self.base_url}/catalogue/page-{page}.html"

            response = requests.get(url)
            response.raise_for_status()
            book_links = self.extract_book_links(response.text)
            # print(book_links)
            # time.sleep(10) 
            for link in book_links:
                book_resp = requests.get(link, headers=HEADERS, timeout=10, allow_redirects=False)

                if book_resp.status_code != 200:
                    print("SKIP (status):", book_resp.status_code, link)
                    continue

                book_resp.raise_for_status()
                book = self.get_product_info(book_resp.text)

                if book is None:
                    print("SKIP (no product table):", link)
                    continue

                print("YIELD:", book)
                yield book   

                # books.append(book)
       
                # print(book_resp.text)
                # time.sleep(10) 
        #         print("FETCHING:", link)
        #         print("STATUS:", book_resp.status_code)
        #         print("URL:", book_resp.url)
        # print("TOTAL BOOKS:", len(books))
        # print(books[0])
        # return books
                    
                
                 
                 
    # def extract_book_links(self, text) -> list[str]:
    #     """
    #         This helper method takes in the content of a book-listing page (a 
    #         string of html) and returns a list of urls of book-detail pages from
    #         which to scrape data.
    #     """

    # def get_product_info(self, text: str) -> dict:
    #     """
    #         This helper method takes in the content of a book-detail page (a 
    #         string of html) and returns a dictionary corresponding to a record
    #         in the output JSON file.
    #     """
