from django.shortcuts import render


def home(request):
    return render(request, "home.html", {"name": "Adyuer de Jesús Ojeda Badel"})


def about(request):
    return render(request, "about.html")
