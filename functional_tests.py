from selenium import webdriver
from django.test import LiveServerTestCase
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import unittest

class NewVisitorTest(LiveServerTestCase):
    def setUp(self):
        self.browser = webdriver.Firefox()
        
    def tearDown(self):
        self.browser.quit()
        
    def test_can_start_a_todo_list(self):
        self.browser.get(self.live_server_url)
        self.assertIn("Hello Django", self.browser.title)
        body_text = self.browser.find_element(By.TAG_NAME,"body").text
        self.assertIn("Anupong", body_text)
        
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        inputbox.send_keys('Buy peacock feathers')
        inputbox.send_keys(Keys.ENTER)
        time.sleep(1)
        
        self.assertIn('Buy peacock feathers', self.browser.page_source)
        
        # self.fail('Finish the test!')
        
if __name__ == '__main__':
    unittest.main()