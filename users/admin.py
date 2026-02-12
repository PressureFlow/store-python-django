from django.contrib import admin
from users.models import User
from products.admin import BasketAdmin


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active',  )
    search_fields = ('username', 'email', 'first_name', 'last_name')
    fields = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active', 'date_joined', 'last_login', 'is_superuser','user_permissions')
    inlines = (BasketAdmin,)


