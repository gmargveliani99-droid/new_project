from django.urls import path
from . import views

urlpatterns = [
    path('hello/', views.hello_view),
    path('about/', views.about_view),
    path('item/<int:item_id>/', views.item_detail_view, name='item_detail'),
]