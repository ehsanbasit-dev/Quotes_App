from django.test import TestCase
from .models import words
from datetime import date
from django.urls import reverse

class WordModel(TestCase):
    def test_model_creation(self):
        q = words.objects.create(
            quote_txt = "Hello",
            author = "Ehsan",
            pub_date = date.today()

            )
        self.assertEqual(q.author,"Ehsan")

class QuoteView(TestCase):
    def test_view_req(self):
        response = self.client.get(reverse("add_quote"))
        self.assertEqual(response.status_code, 200)

















# from django.test import TestCase
# from .models import words
# from datetime import date

# class WordsModelTest(TestCase):
#     def test_words_creation(self):
#         quote = words.objects.create(
#              quote_txt="Hello",
#              author="Ehsan",
#              pub_date=date.today()
#         )
#         self.assertEqual(quote.author, "Ehsan")  


# class QuotesViewTest(TestCase):
#     def test_add_quote_view(self):
#         response = self.client.get(reverse('add_quote'))
#         self.assertEqual(response.status_code, 200)  # page sahi load ho raha?




























