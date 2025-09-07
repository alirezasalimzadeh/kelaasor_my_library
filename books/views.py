from django.http.response import HttpResponse, JsonResponse
from django.shortcuts import render


def books_list(request):
    books = [
        "Harry Potter",
        "The Hobbit",
        "Ender’s Game",
        "Atomic Habits",
        "George Orwell"
    ]
    books_str = "  ".join(f"{i+1}. {title} " for i, title in enumerate(books))
    return HttpResponse(books_str)


def books_json(request):
    content = {
        "1":"HarryPotter",
        "2":"The Hobbit",
        "3":"Ender’s Game",
        "4":"Atomic Habits ",
        "5":"George Orwell"
    }
    return JsonResponse(content, safe=False)