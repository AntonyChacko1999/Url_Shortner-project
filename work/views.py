from django.shortcuts import render,redirect, get_object_or_404
import string, random
from django.views.generic import View,FormView
from work.models import *
from work.forms import URLForm

def generate_short_code(length=5):
    
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))  #  To Generate a unique short code

class HomeView(FormView):
    template_name = "homepage.html"
    form_class = URLForm

    def form_valid(self, form):
        original_url = form.cleaned_data['original_url']
        short_code = generate_short_code()

        # Ensure unique code
        while ShortUrl.objects.filter(short_code=short_code).exists():
            short_code = generate_short_code()

        short_obj = ShortUrl.objects.create(original_url=original_url, short_code=short_code)
        short_url = self.request.build_absolute_uri('/') + short_obj.short_code

        return self.render_to_response(self.get_context_data(form=form, short_url=short_url))

class RedirectView(View):
    def get(self, request, code):
        url_obj = get_object_or_404(ShortUrl, short_code=code)
        return redirect(url_obj.original_url)
