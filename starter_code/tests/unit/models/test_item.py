from unittest import TestCase

from models.item import ItemModel

class ItemModel(TestCase):
    def test_create_item(self):
        item = ItemModel('test', 19.99)

        self.assertEqual(item, 'test',
                         "The name of the item after does not equal the constructor argument.")
        self.assertEqual(item.price, 19.99,
                         "The name of the item after does not equal the constructor argument.")

    def item_json(self):
        item = ItemModel('test', 19.99)
        expected = {
                    'name': "test",
                    'price': 19.99
        }

        self.assertEqual(item.json(), expected,
                  "The JSon export of the item is incorrect. Expected {} but got this {}."
                         )



