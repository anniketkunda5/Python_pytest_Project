from selenium.webdriver.common.by import By

from pageObjects.Shop import ShopPage
from utils.browserutils import BrowserUtils


class LoginPage(BrowserUtils):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver=driver
        self.username_input=(By.CSS_SELECTOR, "#username")
        self.password=(By.NAME, "password")
        self.termsButton=(By.CSS_SELECTOR, "#terms")
        self.sign_button=(By.ID, "signInBtn")


    def login(self,username,password):
        self.driver.find_element(*self.username_input).send_keys(username)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.termsButton).click()
        self.driver.find_element(*self.sign_button).click()
        shop_page = ShopPage(self.driver)
        return shop_page