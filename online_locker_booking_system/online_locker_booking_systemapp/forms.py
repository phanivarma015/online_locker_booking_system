from django import forms
from .models import *

class ContactForms(forms.ModelForm):
    class Meta:
        model = Contact
        fields = '__all__'

class CustomerForms(forms.ModelForm):
    class Meta:
        model = Customer
        exclude = ['status']

class AdminForms(forms.ModelForm):
        class Meta:
            model = Admin
            fields = '__all__'

class NotificationForms(forms.ModelForm):
    class Meta:
        model = Notifications
        exclude = ['date_time']

class VendorForms(forms.ModelForm):
    class Meta:
        model = Vendor
        exclude = ['status']

class BlogForms(forms.ModelForm):
    class Meta:
        model = Blog
        exclude = ['date_time']

class LockForms(forms.ModelForm):
    class Meta:
        model = Lock
        fields = '__all__'

class BookLockerForms(forms.ModelForm):
    class Meta:
        model = BookLocker
        exclude = ['status','checkout_datetime','final_amount']
