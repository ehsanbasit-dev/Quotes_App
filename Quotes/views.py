from django.shortcuts import render,redirect, get_object_or_404
from .form import QuoteForm
from .models import Words

# quote_list View
def quote_list(request):
  quotes = Words.objects.all()
  return render(request, "Quotes/quote_list.html", {"quotes":quotes})

# Add_quote View
def add_quote(request):
 if request.method == "POST":
   form = QuoteForm(request.POST)
   
   if form.is_valid():
      form.save()
      return redirect ('quote_list')
   
 else:
     form = QuoteForm()
 return render(request,'Quotes/add_quote.html', {'form':form})

# Edit_quote View
def edit_quote(request, id):
  quote = get_object_or_404(Words, id=id)

  if request.method == "POST":
    form = QuoteForm(request.POST, instance=quote)
   
    if form.is_valid():
      form.save()
      return redirect ('quote_list')
   
  else:
     form = QuoteForm(instance=quote)

  return render(request,'Quotes/edit_quote.html',{'form':form})

# Delete_quote View
def delete_quote(request, id):
  quote = get_object_or_404(Words, id=id)

  if request.method == "POST":
     quote.delete()
     return redirect('quote_list')
  return render(request, 'Quotes/delete_quote.html', {"quote":quote})


   

