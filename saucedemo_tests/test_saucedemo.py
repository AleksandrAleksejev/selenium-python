import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


class SauceDemoTests(unittest.TestCase):
    def setUp(self):
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service)
        self.driver.get("https://www.saucedemo.com/v1/")
        self.driver.implicitly_wait(5)

    def tearDown(self):
        self.driver.quit()

    def test_login_with_valid_user(self):
        """Logi sisse õige kasutajaga"""
        self.driver.find_element(By.ID, "user-name").send_keys("standard_user")
        self.driver.find_element(By.ID, "password").send_keys("secret_sauce")
        self.driver.find_element(By.ID, "login-button").click()
        inventory = self.driver.find_element(By.CLASS_NAME, "inventory_list")
        self.assertTrue(inventory.is_displayed())

    def test_login_locked_out_user_error(self):
        """Viga blokeeritud kasutajaga sisselogimisel"""
        self.driver.find_element(By.ID, "user-name").send_keys("locked_out_user")
        self.driver.find_element(By.ID, "password").send_keys("secret_sauce")
        self.driver.find_element(By.ID, "login-button").click()
        error = self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
        self.assertIn("locked out", error.text.lower())

    def test_title_and_logo_present(self):
        """Sisselogimislehel pealkirja ja logo kontrollimine"""
        self.assertIn("Swag Labs", self.driver.title)
        logo = self.driver.find_element(By.CLASS_NAME, "login_logo")
        self.assertTrue(logo.is_displayed())

    def test_add_to_cart_and_cart_badge(self):
        """Toote lisamine ostukorvi ja ikooni kontrollimine"""
        self.driver.find_element(By.ID, "user-name").send_keys("standard_user")
        self.driver.find_element(By.ID, "password").send_keys("secret_sauce")
        self.driver.find_element(By.ID, "login-button").click()
        add_button = self.driver.find_element(By.CSS_SELECTOR, ".inventory_item button")
        add_button.click()
        cart_badge = self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
        self.assertEqual(cart_badge.text, "1")

    def test_logout_functionality(self):
        """Logi välja ja naase sisselogimislehele"""
        self.driver.find_element(By.ID, "user-name").send_keys("standard_user")
        self.driver.find_element(By.ID, "password").send_keys("secret_sauce")
        self.driver.find_element(By.ID, "login-button").click()
        self.driver.find_element(By.ID, "react-burger-menu-btn").click()
        self.driver.find_element(By.ID, "logout_sidebar_link").click()
        login_btn = self.driver.find_element(By.ID, "login-button")
        self.assertTrue(login_btn.is_displayed())


if __name__ == "__main__":
    unittest.main()
