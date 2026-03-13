from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .models import Service
from .forms import ServiceRequestForm


def index(request):
    services = Service.objects.filter(is_active=True)[:4]  # Get first 4 active services
    form = ServiceRequestForm()

    context = {
        'services': services,
        'form': form,
    }
    return render(request, 'landing/index.html', context)


def submit_request(request):
    if request.method == 'POST':
        form = ServiceRequestForm(request.POST)
        if form.is_valid():
            form.save()
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': True,
                    'message': 'Your request has been submitted successfully! We will contact you shortly.'
                })
            messages.success(request, 'Your request has been submitted successfully! We will contact you shortly.')
            return redirect('landing:index')
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': False,
                    'errors': form.errors
                }, status=400)

    return redirect('landing:index')