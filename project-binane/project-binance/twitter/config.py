from dotenv import load_dotenv, find_dotenv

import os


load_dotenv(find_dotenv())


class Settings:
    def __init__(self):
        self.username = os.getenv('TWEET_USERNAME')
        self.email = os.getenv('EMAIL')
        self.password = os.getenv('PASSWORD')


# <input type="submit" class="Button EdgeButton EdgeButton--primary" value="Start">
