from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Donante, Causa, Donacion

admin.site.register(Donante)
admin.site.register(Causa)
admin.site.register(Donacion)
