from django.shortcuts import render, redirect
from .models import Application
from .forms import ApplicationForm


def application_list(request):
    applications = Application.objects.all().order_by('-date_applied')
    return render(request, 'applications/application_list.html', {'applications': applications})

def application_create(request):
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('application_list')
    else:
        form = ApplicationForm()
    return render(request, 'applications/application_form.html', {'form': form})
