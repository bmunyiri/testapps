from django.urls import path
from . import views

urlpatterns = [
    # The main page shows the form
    path('', views.index, name='index'), 
    
    # The /show-word/ page displays the result
    path('show-word/', views.show_word, name='show_word'), 
]
