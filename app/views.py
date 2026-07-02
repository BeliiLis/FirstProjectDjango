from django.http import HttpResponse
import datetime
import os

def home_view(request):
    """
    Главная страница. Возвращает список доступных страниц.
    """
    pages = [
        {'name': 'Текущее время', 'url': '/current_time/'},
        {'name': 'Содержимое рабочей директории', 'url': '/workdir/'},
    ]
    html = "<h1>Добро пожаловать!</h1><ul>"
    for page in pages:
        html += f"<li><a href='{page['url']}'>{page['name']}</a></li>"
    html += "</ul>"
    return HttpResponse(html)


def current_time_view(request):
    """
    Страница с текущим временем.
    """
    now = datetime.datetime.now()
    formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
    return HttpResponse(f"<h1>Текущее время</h1><p>{formatted_time}</p>")


def workdir_view(request):
    """
    Страница со списком файлов в текущей рабочей директории.
    """
    try:
        files = os.listdir('.')
    except FileNotFoundError:
        return HttpResponse("<h1>Ошибка</h1><p>Директория не найдена.</p>")

    html = "<h1>Содержимое рабочей директории</h1><ul>"
    for file in files:
        html += f"<li>{file}</li>"
    html += "</ul>"
    return HttpResponse(html)