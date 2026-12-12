from django.contrib import admin

from HomeQuest.models import House

admin.site.site_title="HomeQuest"
admin.site.site_header="HomeQuest MIS"
admin.site.index_title="HomeQuest MIS Administration"

# Register your models here.
@admin.register(House)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'price', 'type', 'location', 'is_available')
    search_fields = ('name', 'location', 'type')
    list_filter = ('type', 'is_available')
    ordering = ('name', '-price')