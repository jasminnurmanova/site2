from django.shortcuts import render
from django.http import HttpResponse
from .models import News,Category
def home_page(request):
    categories=Category.objects.all()
    context={'categories':categories}
    return render(request,'home_page.html',context)

def news_func(request,pk):
    news=News.objects.filter(category__id=pk)
    return render(request,'news.html',context={'news':news})

def detail_news(request,pk):
    new=News.objects.filter(pk=pk).first()
    print(111, new)
    return render(request,'detail.html',{'new':new})