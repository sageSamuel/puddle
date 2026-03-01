from django.urls import path #importing path function to define URL patterns

from . import views #importing the detail view from the current package's views module

app_name = "item" #setting the application namespace to 'item' for namespacing URL names

urlpatterns = [
    path("<int:pk>/", views.detail, name="item_detail"), #defining a URL pattern that captures an integer parameter 'pk' and maps it to the detail view
]
