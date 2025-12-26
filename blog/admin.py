from django.contrib import admin

# Register your models here.
from.models import Category, Company, Product
admin.site.register(Category)
admin.site.register(Company)
admin.site.register(Product)
