from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from HomeQuest.models import House, LandlordRequest


class HouseForm(forms.ModelForm):
    class Meta:
        model = House
        fields = ['name', 'description', 'type', 'price', 'location', 'amenities', 'is_available', 'picture']

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(required=True)
    last_name = forms.CharField(required=True)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control rounded-0'



    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'username', 'password1', 'password2']

class LandlordRequestForm(forms.ModelForm):
    class Meta:
        model = LandlordRequest
        fields = ['phone_number', 'reason']
        widgets = {
            'phone_number': forms.TextInput(attrs={'class': 'form-control rounded-0','placeholder': 'Enter your phone number'}),
            'reason': forms.Textarea(attrs={'class': 'form-control rounded-0','placeholder': 'Why would you like to become a landlord?','rows': 4}),
        }
