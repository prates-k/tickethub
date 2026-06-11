from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    
    ROLE_CHOICES = (
        ('ADMIN' , 'Administrador/Gestor'),
        ('TECH' , 'Técnico de Suporte'),
        ('CLIENT', 'Cliente'),
    )
    
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='CLIENT')
    
    def __str__ (self):
        return f'{self.username} ({self.get_role_display()})'
    
    
class WorkOrder(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Pendente'),
        ('IN_PROGRESS', 'Em Atendimento'),
        ('DONE', 'Concluído'),
        ('CANCELLED', 'Cancelado'),
    )
    
    PRIORITY_CHOICES = (
        ('LOW', 'Baixa'),
        ('MEDIUM', 'Médio'),
        ('HIGH', 'Alto'),
    )
    
    title = models.CharField(max_length=150, verbose_name="Título/Assunto")
    description = models.TextField(verbose_name="Descrição do Problema")
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='MEDIUM', verbose_name="Prioridade")
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='PENDING', verbose_name="Status")
    
    @property
    def duration_in_minutes(self):
        if self.closed_at and self.created_at:
            delta = self.closed_at - self.created_at
            return round(delta.total_seconds() / 60)
        return None
    
    client = models.ForeignKey(
        CustomUser, 
        on_delete=models.CASCADE, 
        related_name='client_orders',
        limit_choices_to={'role': 'CLIENT'},
        verbose_name="Cliente"
    )
    
    technician = models.ForeignKey(
        CustomUser, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='tech_orders',
        limit_choices_to={'role': 'TECH'},
        verbose_name="Técnico Atribuído"
    )

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Aberto em")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Atualizado em")
    closed_at = models.DateTimeField(null=True, blank=True, verbose_name="Concluído em")

    def __str__(self):
        return f"OS #{self.id} - {self.title} [{self.get_status_display()}]"


class TicketComment(models.Model):
    work_order = models.ForeignKey(WorkOrder, on_delete=models.CASCADE, related_name='comments', verbose_name="Ordem de Serviço")
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, verbose_name="Autor")
    content = models.TextField(verbose_name="Mensagem")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Enviado em")

    def __str__(self):
        return f"Comentário de {self.user.username} na OS #{self.work_order.id}"