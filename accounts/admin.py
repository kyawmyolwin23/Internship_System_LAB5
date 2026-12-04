from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, InternshipRequest


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'student_id', 'faculty', 'is_staff', 'is_superuser')
    fieldsets = UserAdmin.fieldsets + (
        ('Academic Information', {'fields': ('student_id', 'faculty')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Academic Information', {'fields': ('student_id', 'faculty')}),
    )


@admin.register(InternshipRequest)
class InternshipRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'student', 'company_name', 'position', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('student__username', 'student__student_id', 'company_name', 'position')
