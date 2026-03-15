from django import forms
from .models import Words

class QuoteForm(forms.ModelForm):
   class Meta: 
       model = Words
       fields = ['quote_txt','author','pub_date']
       widgets = {
           "quote_txt":forms.Textarea(attrs={"placeholder":"Enter your quote"}),
           "author":forms.TextInput(attrs={"placeholder":"Author Name"}),
           "pub_date":forms.DateInput(attrs={"type":"date"})
       }
     