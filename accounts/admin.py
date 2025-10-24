from django.contrib import admin
from accounts.models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('email', 'role', 'phone_number', 'gender')
    list_filter = ('role', 'gender')
    search_fields = ('email', 'phone_number')
