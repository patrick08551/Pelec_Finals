# from django.contrib import admin
# from .models import Student_info, Enrollment_form, Address, Enrollment_payment, Login

# admin.site.register(Student_info)
# admin.site.register(Enrollment_form)
# admin.site.register(Address)
# admin.site.register(Enrollment_payment)
# admin.site.register(Login)

from django.contrib import admin
from .models import Student, Enrollment, Address, Payment

@admin.register(Student)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name')

@admin.register(Enrollment)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('Program', 'Student_ID')

@admin.register(Address)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('Province', 'Municipality')

@admin.register(Payment)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('Email', 'Name')