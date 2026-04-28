from django.contrib import admin
from .models import District, Property, PropertyDetails, Comment, Apartment

class ApartmentInline(admin.TabularInline):
    model = Apartment
    extra = 1

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ('title', 'address')
    inlines = [ApartmentInline]

# Реєструємо наші моделі, щоб вони з'явилися в адмін-панелі
admin.site.register(District)
admin.site.register(PropertyDetails)
admin.site.register(Comment)
admin.site.register(Apartment)