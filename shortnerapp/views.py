from django.shortcuts import render

# Create your views here.
import string, random
from django.shortcuts import render, redirect, get_object_or_404
from .models import URL

def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    while True:
        code = ''.join(random.choices(chars, k=length))
        if not URL.objects.filter(short_code=code).exists():
            return code

def home(request):
    short_url = None
    if request.method == 'POST':
        original_url = request.POST.get('url')
        code = generate_short_code()
        url_obj = URL.objects.create(original_url=original_url, short_code=code)
        short_url = request.build_absolute_uri(f'/{code}')
    return render(request, 'home.html', {'short_url': short_url})

def redirect_to_original(request, code):
    url_obj = get_object_or_404(URL, short_code=code)
    return redirect(url_obj.original_url)