from django.contrib import admin
from .models import Meinproduct , Test



# Register your models here.
class ProductAdmin(admin.ModelAdmin):
    list_display=['name' ,'price','active','category']
    list_display_links =['price']

    list_editable=['name','category']
    search_fields=['name']
    list_filter=['name','category']

admin.site.register(Meinproduct ,ProductAdmin)
admin.site.register(Test)
admin.site.site_header='BassaM.D'
admin.site.site_title='Alfalah'