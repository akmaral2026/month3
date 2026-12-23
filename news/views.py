from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def news_view(request):
    return HttpResponse('Возвращение людей к Луне. Астронавты миссии NASA Artemis II совершили девятидневный облёт обратной стороны Луны, удалившись от Земли дальше, чем любой человек в истории.')


def about_me_view(request):
    return HttpResponse('Привет меня зовут Акмарал. На данный момент изучаю язык Python и учусь в Политехе.')