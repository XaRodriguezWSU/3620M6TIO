from django.urls import path
from . import views

urlpatterns = [
    path('', views.ImageUploadView.as_view()),
    path('images', views.ImageView.as_view()),
    path('thank_you', views.ThankYouView.as_view())
]
