from django.urls import path
from . import views 

urlpatterns = [

    path('', views.quote_list, name ='quote_list'),
    path('add-quote/', views.add_quote, name ='add_quote'),
    path('edite/<int:id>/', views.edit_quote, name ='edit_quote'),
    path('delete/<int:id>/', views.delete_quote, name ='delete_quote'),
    
]
    

