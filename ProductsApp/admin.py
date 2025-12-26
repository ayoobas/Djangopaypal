from django.contrib import admin
from .  models import Product
from import_export.admin import ImportExportModelAdmin
from import_export import resources
from django.http import HttpResponse
from django.contrib.auth.models import User

admin.site.site_header = 'OBAZ Ecommerce'
#admin.site.register(models.Product)

# Register your models here.
@admin.register(Product)
class ProductModelAdmin(ImportExportModelAdmin):
    list_display = ('id','name', 'description', 'price')

