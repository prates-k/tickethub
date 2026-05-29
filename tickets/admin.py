from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, WorkOrder, TicketComment

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Perfil de Acesso', {'fields': ('role',)}),
    )
    list_display = ['username', 'email', 'role', 'is_staff']

class TicketCommentInline(admin.TabularInline):
    model = TicketComment
    extra = 1

@admin.register(WorkOrder)
class WorkOrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'client', 'technician', 'priority', 'status', 'created_at']
    list_filter = ['status', 'priority', 'created_at']
    search_fields = ['title', 'description']
    inlines = [TicketCommentInline]