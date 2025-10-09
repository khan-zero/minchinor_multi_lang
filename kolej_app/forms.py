from django import forms
from .models import Registration

class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ['full_name', 'phone_number', 'email', 'message']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': "To'liq ismingiz"}),
            'phone_number': forms.TextInput(attrs={'placeholder': 'Telefon raqamingiz'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Elektron pochta (ixtiyoriy)'}),
            'message': forms.Textarea(attrs={'placeholder': 'Xabar (ixtiyoriy)', 'rows': 4}),
        }
        labels = {
            'full_name': "To'liq ism",
            'phone_number': 'Telefon raqami',
            'email': 'Elektron pochta',
            'message': 'Xabar',
        }
        error_messages = {
            'full_name': {
                'required': "To'liq ismingizni kiritishingiz shart.",
            },
            'phone_number': {
                'required': "Telefon raqamingizni kiritishingiz shart.",
            },
        }