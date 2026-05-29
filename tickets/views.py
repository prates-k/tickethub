from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import WorkOrder

@login_required
def redirect_dashboard(request):
    if request.user.role == 'TECH' or request.user.is_staff:
        return redirect('tech_dashboard')
    return redirect('client_dashboard')

@login_required
def client_dashboard(request):
    if request.user.role == 'TECH':
        return redirect('tech_dashboard')
    
    orders = WorkOrder.objects.filter(client=request.user).order_by('-created_at')
    return render(request, 'tickets/client_dashboard.html', {'orders': orders})

@login_required
def tech_dashboard(request):
    if request.user.role == 'CLIENT' and not request.user.is_staff:
        return redirect('client_dashboard')
        
    orders = WorkOrder.objects.all().order_by('-priority', '-created_at')
    return render(request, 'tickets/tech_dashboard.html', {'orders': orders})

@login_required
def create_ticket(request):
    if request.user.role == 'TECH':
        return redirect('tech_dashboard')

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        priority = request.POST.get('priority', 'MEDIUM')

        WorkOrder.objects.create(
            title=title,
            description=description,
            priority=priority,
            client=request.user
        )
        return redirect('client_dashboard')
        
    return render(request, 'tickets/create_ticket.html')