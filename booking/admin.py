from django.contrib import admin
from .models import *

class ResortImageInline(admin.TabularInline):
    model = ResortImage
    extra = 3

class ResortAdmin(admin.ModelAdmin):
    inlines = [ResortImageInline]

admin.site.register(Resort, ResortAdmin)
admin.site.register(Booking)
admin.site.register(Review)
admin.site.register(Favourite)
admin.site.register(Package)
admin.site.register(Notification)