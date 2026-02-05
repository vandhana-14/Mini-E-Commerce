from django.shortcuts import render
from .models import accessories_details
# Create your views here.
def home(request):
    accessories=accessories_details.objects.all()
    return render(request,'index.html')