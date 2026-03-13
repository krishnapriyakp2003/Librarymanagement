from django.urls import path
from .import views

urlpatterns = [
    path("",views.home,name="home"),
    path("add_book/",views.add_book,name="add_book"),
    path("add_author/",views.add_author,name="add_author"),
    path("edit_book/<int:id>",views.edit_book,name="edit_book"),
    path("delete_book/<int:id>",views.delete_book,name="delete_book")
]