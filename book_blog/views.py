from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def favourite_books(request):
    return HttpResponse(
        'Маленький принц<br>'
        'Грозовой перевал<br>'
        'Приют грез<br>'
        'Ак кеме<br>'
        'Алхимик<br>'
    )

def favourite_authors(request):
    return HttpResponse(
        'Антуан де Сент-Экзюпери<br>'
        'Эмили Бронте<br>'
        'Эрих Мария Ремарк<br>'
        'Чынгыз Айтматов<br>'
        'Пауло Коэльо<br>'
    )

def about_ich(request):
    return HttpResponse('Привет, меня зовут Акмарал. Я учусь в Политехе на 4м курсе, а также учусь программированию на языке Python.')