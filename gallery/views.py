from django.shortcuts import render
from django.views.generic.edit import CreateView
from django.views.generic import ListView
from django.views.generic.base import TemplateView

from .models import Image

# Create your views here.
class ImageUploadView(CreateView):
    model = Image
    template_name = 'gallery/image_upload.html'
    fields = '__all__'
    success_url = '/gallery/images'

class ImageView(ListView):
    model = Image
    template_name = 'gallery/images.html'
    context_object_name = 'images'

class ThankYouView(TemplateView):
    template_name = 'gallery/thank_you.html'