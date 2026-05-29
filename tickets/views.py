from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import WorkOrder, TicketComment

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

@login_required
def assume_ticket(request, pk):
    if request.user.role == 'CLIENT' and not request.user.is_staff:
        return redirect('client_dashboard')
        
    ticket = get_object_or_404(WorkOrder, pk=pk)
    ticket.technician = request.user
    ticket.status = 'IN_PROGRESS'
    ticket.save()
    
    return redirect('ticket_detail', pk=pk)

@login_required
def ticket_detail(request, pk):
    ticket = get_object_or_404(WorkOrder, pk=pk)
    
    if request.user.role == 'CLIENT' and ticket.client != request.user:
        return redirect('client_dashboard')
        
    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            TicketComment.objects.create(
                work_order=ticket,
                user=request.user,
                content=content
            )
        return redirect('ticket_detail', pk=pk)
        
    comments = ticket.comments.all().order_by('created_at')
    
    return render(request, 'tickets/ticket_detail.html', {
        'ticket': ticket,
        'comments': comments
    })