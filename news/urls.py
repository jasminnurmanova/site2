from django.urls import path
from .views import home_page,detail_news,news_func

urlpatterns=[
    path('',home_page,name='home_page'),
    path('news/<int:pk>/',news_func,name='news'),
    path('detail/<int:pk>/',detail_news, name='detail')

]