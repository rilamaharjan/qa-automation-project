import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By

URL = "https://rilamaharjan.github.io/portfolio/"


class PortfolioTests(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.implicitly_wait(5)
        self.driver.get(URL)

    def tearDown(self):
        self.driver.quit()

    def find(self, selector):
        return self.driver.find_element(By.CSS_SELECTOR, selector)

    def is_valid(self, element):
        return self.driver.execute_script("return arguments[0].checkValidity()", element)

    def test_title_shows_name(self):
        self.assertIn("Rila Maharjan", self.driver.title)

    def test_about_link(self):
        self.find("#links a[href='#about']").click()
        self.assertTrue(self.driver.current_url.endswith("#about"))

    def test_empty_form_is_rejected(self):
        self.assertFalse(self.is_valid(self.find("#form")))

    def test_invalid_email_is_rejected(self):
        email = self.find("#email")
        email.send_keys("abc")
        self.assertFalse(self.is_valid(email))

    def test_mobile_menu_opens(self):
        self.driver.set_window_size(500, 900)
        self.find("#menu").click()
        self.assertTrue(self.find("#links").is_displayed())


if __name__ == "__main__":
    unittest.main(verbosity=2)
