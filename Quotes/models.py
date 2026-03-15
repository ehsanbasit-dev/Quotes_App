from django.db import models
from datetime import date

class Words(models.Model):
    quote_txt = models.CharField(max_length=250)
    author = models.CharField(max_length=70)
    pub_date = models.DateField(default=date.today())

    def __str__(self):
        return self.quote_txt
    
