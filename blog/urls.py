from django.urls import path

from . import views

app_name = 'blog'

urlpatterns =[
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('category/<slug:slug>/', views.category_detail, name='category_detail'),
    path('posts/<slug:slug>/', views.post_detail, name='post_detail'),
    path('<slug:slug>/', views.page_detail, name='page_detail'),
]