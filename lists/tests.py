from django.test import TestCase
from lists.models import Item

# Create your tests here.
class HomePageTest(TestCase):
    def test_uses_home_template(self):
        response = self.client.get("/")
        self.assertTemplateUsed(response, "home.html")  

    def test_renders_homepage_content(self):
        response = self.client.get("/")
        self.assertContains(response, "Hello Django")
        self.assertContains(response, "Anupong")
        
class ItemModelTest(TestCase):

    def test_saving_and_retrieving_items(self):
        first_item = Item()
        first_item.text = 'Item the first'
        first_item.save()

        second_item = Item()
        second_item.text = 'Item the second'
        second_item.save()

        saved_items = Item.objects.all()
        self.assertEqual(saved_items.count(), 2)

        first_saved_item = saved_items[0]
        second_saved_item = saved_items[1]
        self.assertEqual(first_saved_item.text, 'Item the first')
        self.assertEqual(second_saved_item.text, 'Item the second')