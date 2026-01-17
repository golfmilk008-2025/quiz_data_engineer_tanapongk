"""
This is the main driver of the task. Please import and call the appropriate
functions/objects to get the desired output.
"""


# def main():
#     raise NotImplementedError


# if __name__ == '__main__':
#     main()



##-----------------------------
from src.scraper import BookScraper
from src.framework import Framework
from src.transformer import BookTransformer

def main():
    scraper = BookScraper("http://books.toscrape.com")
    transformer=BookTransformer()
    Framework( scraper, transformer).run()
    
    # transformer.run()
    
if __name__ == "__main__":
    main()

##-----------------------------

