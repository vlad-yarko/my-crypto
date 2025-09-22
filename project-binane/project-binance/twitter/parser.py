from time import sleep

from re import search

from random import randint, random

from selenium.webdriver.common.keys import Keys
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from bs4 import BeautifulSoup

from urllib3.exceptions import ReadTimeoutError

from config import Settings
from accounts import accounts
from binance.buy_token import open_order

# selenium.common.exceptions

URL = 'https://x.com/KANYEWEST'
# URL = ''


def get_token(html: str) -> str:
    soup = BeautifulSoup(html, 'lxml')
    tweet = soup.find('article',
                      class_="css-175oi2r r-18u37iz r-1udh08x r-1c4vpko r-1c7gwzm r-o7ynqc r-6416eg r-1ny4l3l r-1loqt21")
    tweet_text = tweet.find(
        'div',
        {
            'dir': 'auto',
            'lang': 'en',
            'class': 'css-146c3p1 r-8akbws r-krxsd3 r-dnmrzs r-1udh08x r-1udbk01 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41 r-bnwqim',
            'data-testid': 'tweetText'
        }
    ).find('span', class_="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3").text
    token = search(r"\$[A-Z\d]+", tweet_text)
    if token:
        return token.group()
    return ''


def scrape() -> None:
    # this selenium scrapper is designed for chrome browser
    # settings = Settings()
    # options = uc.ChromeOptions()
    # options.add_argument("--start-maximized")
    # options.add_argument("--disable-blink-features=AutomationControlled")

    # driver = uc.Chrome(options=options, use_subprocess=True)
    settings = Settings()
    driver = Chrome()

    driver.set_page_load_timeout(7)
    driver.get('https://x.com/i/flow/login?lang=en')

    sleep(randint(2, 4))

    email_field = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "r-30o5oe"))
    )
    email_field.send_keys(settings.email)
    email_field.send_keys(Keys.RETURN)

    # sleep(14)
    sleep(randint(2, 4))

    username_field = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "r-30o5oe"))
    )
    username_field.send_keys(settings.username)
    username_field.send_keys(Keys.RETURN)

    sleep(randint(2, 4))

    password_field = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "password"))
    )
    password_field.send_keys(settings.password)
    password_field.send_keys(Keys.RETURN)

    sleep(randint(2, 4))

    driver.get(URL)

    counter = 0
    account_index = 0
    account_indexes = len(accounts) - 1
    iteration = 0

    while True:

        try:
            button = WebDriverWait(driver, 2).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="empty_state_button_text"]'))
            )
            button.click()

            token = ''

            try:
                WebDriverWait(driver, 1.5).until(
                    EC.presence_of_element_located((By.XPATH, '//*[text()="Something went wrong. Try reloading."]')
                ))
                print('afdsafsafafafdsafaffdafsfsafs')
            except ReadTimeoutError:
                print('c')
                driver.refresh()
                continue
            except Exception:
                try:
                    WebDriverWait(driver, 1.5).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="tweet"]'))
                    )

                    # Here are tokens that can be in tweet
                    # If there are something, list would be not empty otherwise it is empty
                    # With variable 'tokens' you can do whatever you want
                    token = get_token(driver.page_source)
                    print(token)
                    if token:
                        open_order(
                            token_name=token,
                            side='BUY',
                            amount='balance/price'
                        )

                    # sleep(random())
                    counter += 1
                    iteration += 1

                    # print(tokens)
                    print(f'token - {counter}')
                    print(f'iteration - {iteration}')

                    sleep(random() * 2)

                    # raise ValueError('')

                    try:
                        driver.refresh()
                        continue
                    except ReadTimeoutError:
                        print('a')
                        driver.refresh()
                        continue
                    # driver.refresh()

                except ReadTimeoutError:
                    print('b')
                    driver.refresh()
                    continue
                except Exception:
                    print('exc')
                    counter += 1
                    iteration += 1
                    print(f'token - {counter}')
                    print(f'iteration - {iteration}')
                    sleep(random())

                    # raise ValueError('')

                    try:
                        driver.refresh()
                        continue
                    except ReadTimeoutError:
                        print('a')
                        driver.refresh()
                        continue

            raise ValueError('')

        except Exception:
            driver.get('https://x.com/i/flow/login?lang=en')

            account = accounts[account_index]
            account_index += 1
            if account_index == account_indexes:
                account_index = 0

            print(account)

            try:
                email_field = WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.CLASS_NAME, "r-30o5oe"))
                )
                email_field.send_keys(account['email'])
                email_field.send_keys(Keys.RETURN)

                try:
                    password_field = WebDriverWait(driver, 2).until(
                        EC.presence_of_element_located((By.NAME, "password"))
                    )
                    password_field.send_keys(account['password'])
                    password_field.send_keys(Keys.RETURN)
                    sleep(random())
                except TimeoutException:
                    username_field = WebDriverWait(driver, 5).until(
                        EC.presence_of_element_located((By.CLASS_NAME, "r-30o5oe"))
                    )
                    username_field.send_keys(account['username'])
                    username_field.send_keys(Keys.RETURN)

                    sleep(random())

                    password_field = WebDriverWait(driver, 2).until(
                        EC.presence_of_element_located((By.NAME, "password"))
                    )
                    password_field.send_keys(account['password'])
                    password_field.send_keys(Keys.RETURN)
                    sleep(random() * 3)

                # password_field = WebDriverWait(driver, 5).until(
                #     EC.presence_of_element_located((By.NAME, "password"))
                # )
                # password_field.send_keys(account['password'])
                # password_field.send_keys(Keys.RETURN)
                # sleep(random() * 3)

                print('Before get')
                # sleep(random() * 2)
                driver.get(URL)
                # sleep(random() * 2)
                # driver.get('https://x.com/KANYEWEST')
                print('after get')

                iteration = 0
                # sleep(random())
                continue

            except ReadTimeoutError:
                print('f')
                driver.refresh()
                continue
            except Exception:
                # driver.get('https://x.com/KANYEWEST')
                driver.get('https://x.com/i/flow/login?lang=en')
                continue
# <button role="button" class="css-175oi2r r-sdzlij r-1phboty r-rs99b7 r-lrvibr r-2yi16 r-1qi8awa r-3pj75a r-1loqt21 r-o7ynqc r-6416eg r-1ny4l3l" type="button" style="background-color: rgb(29, 155, 240); border-color: rgba(0, 0, 0, 0);"><div dir="ltr" class="css-146c3p1 r-bcqeeo r-qvutc0 r-37j5jr r-q4m81j r-a023e6 r-rjixqe r-b88u0q r-1awozwy r-6koalj r-18u37iz r-16y2uox r-1777fci" style="color: rgb(255, 255, 255);"><svg viewBox="0 0 24 24" aria-hidden="true" class="r-4qtqp9 r-yyyyoo r-dnmrzs r-bnwqim r-lrvibr r-m6rgpd r-1gs4q39 r-z80fyv r-19wmn03" style="color: rgb(255, 255, 255);"><g><path d="M12 4c-4.418 0-8 3.58-8 8s3.582 8 8 8c3.806 0 6.993-2.66 7.802-6.22l1.95.44C20.742 18.67 16.76 22 12 22 6.477 22 2 17.52 2 12S6.477 2 12 2c3.272 0 6.176 1.57 8 4V3.5h2v6h-6v-2h2.616C17.175 5.39 14.749 4 12 4z"></path></g></svg><span class="css-1jxf684 r-dnmrzs r-1udh08x r-1udbk01 r-3s2u2q r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3 r-a023e6 r-rjixqe"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3">Retry</span></span></div></button>


# Sorry, you are rate limited. Please wait a few moments then try again.
#
# Your
# account is suspended and is not permitted
# to
# perform
# this
# action.
# data-testid="tweet"
