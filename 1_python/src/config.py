import os


config = {}

config['RAW_DIRECTORY'] = os.getenv('RAW_DIRECTORY','/Users/golf/Library/Mobile Documents/com~apple~CloudDocs/quiz_data_engineer/1_python/data/raw' )
config['TRANSFORMED_DIRECTORY'] = os.getenv('TRANSFORMED_DIRECTORY', '/Users/golf/Library/Mobile Documents/com~apple~CloudDocs/quiz_data_engineer/1_python/data/transformed')
