from django.contrib import admin

from main.models import *

admin.site.register(Author)
admin.site.register(Customer)
admin.site.register(Book)
admin.site.register(Order)