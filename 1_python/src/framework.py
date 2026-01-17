"""
This file contains the framework that defines how the different classes will 
work together.
"""

# def flow() -> None:
#     """
#         This framework will run the Scraper's job before calling the Transformer
#         to transformed the scraped data.
#     """
##-----------------------------

class Framework:
    def __init__(self, scraper, transformer=None)-> None: 
        self.scraper = scraper
        self.transformer = transformer

    def run(self)-> None:
        self.scraper.run()
        if self.transformer:
            self.transformer.run()
