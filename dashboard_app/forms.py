from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from kolej_app.models import HeroSection, Profession, News, AboutUs, Advantage, ContactInfo, ProfessionCategory

class DashboardUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email', 'first_name', 'last_name')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['email'].required = True
        self.fields['first_name'].required = True
        self.fields['last_name'].required = True

        # Add Uzbek labels
        self.fields['username'].label = "Foydalanuvchi nomi"
        self.fields['email'].label = "Elektron pochta"
        self.fields['first_name'].label = "Ism"
        self.fields['last_name'].label = "Familiya"
        self.fields['password2'].label = "Parolni tasdiqlash"

        # Add Uzbek error messages
        self.fields['username'].error_messages['required'] = "Foydalanuvchi nomini kiritishingiz shart."
        self.fields['username'].error_messages['unique'] = "Bu foydalanuvchi nomi allaqachon mavjud."
        self.fields['email'].error_messages['required'] = "Elektron pochtani kiritishingiz shart."
        self.fields['email'].error_messages['invalid'] = "Yaroqli elektron pochta manzilini kiriting."
        self.fields['first_name'].error_messages['required'] = "Ismingizni kiritishingiz shart."
        self.fields['last_name'].error_messages['required'] = "Familiyangizni kiritishingiz shart."

class HeroSectionForm(forms.ModelForm):
    class Meta:
        model = HeroSection
        fields = '__all__'
        labels = {
            'title': "Sarlavha",
            'description': "Tavsif",
            'button_text': "Tugma matni",
            'button_url': "Tugma URL manzili",
            'image': "Rasm",
        }
        error_messages = {
            'title': {
                'required': "Sarlavhani kiritishingiz shart.",
            },
            'description': {
                'required': "Tavsifni kiritishingiz shart.",
            },
            'button_text': {
                'required': "Tugma matnini kiritishingiz shart.",
            },
            'button_url': {
                'required': "Tugma URL manzilini kiritishingiz shart.",
            },
            'image': {
                'required': "Rasmni yuklashingiz shart.",
            },
        }

class ProfessionCategoryForm(forms.ModelForm):
    class Meta:
        model = ProfessionCategory
        fields = '__all__'
        labels = {
            'name': "Kategoriya nomi",
            'slug': "Slug",
        }
        error_messages = {
            'name': {
                'required': "Kategoriya nomini kiritishingiz shart.",
            },
        }

class ProfessionForm(forms.ModelForm):
    category = forms.ModelChoiceField(queryset=ProfessionCategory.objects.all(), empty_label="Kategoriyani tanlang")

    class Meta:
        model = Profession
        fields = '__all__'
        labels = {
            'title': "Sarlavha",
            'description': "Tavsif",
            'icon': "Belgisi (emoji yoki sinf nomi)",
            'category': "Kategoriya",
        }
        error_messages = {
            'title': {
                'required': "Sarlavhani kiritishingiz shart.",
            },
            'description': {
                'required': "Tavsifni kiritishingiz shart.",
            },
            'icon': {
                'required': "Belgini kiritishingiz shart.",
            },
        }

class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        fields = '__all__'
        labels = {
            'title': "Sarlavha",
            'content': "Kontent",
            'pub_date': "Nashr sanasi",
            'slug': "Slug",
        }
        error_messages = {
            'title': {
                'required': "Sarlavhani kiritishingiz shart.",
            },
            'content': {
                'required': "Kontentni kiritishingiz shart.",
            },
        }

class AboutUsForm(forms.ModelForm):
    class Meta:
        model = AboutUs
        fields = '__all__'
        labels = {
            'title': "Sarlavha",
            'content': "Kontent",
            'image': "Rasm",
            'is_active': "Aktiv",
        }
        error_messages = {
            'title': {
                'required': "Sarlavhani kiritishingiz shart.",
            },
            'content': {
                'required': "Kontentni kiritishingiz shart.",
            },
        }

class AdvantageForm(forms.ModelForm):
    class Meta:
        model = Advantage
        fields = '__all__'
        labels = {
            'title': "Sarlavha",
            'description': "Tavsif",
            'icon': "Belgisi (emoji yoki sinf nomi)",
        }
        error_messages = {
            'title': {
                'required': "Sarlavhani kiritishingiz shart.",
            },
            'description': {
                'required': "Tavsifni kiritishingiz shart.",
            },
            'icon': {
                'required': "Belgini kiritishingiz shart.",
            },
        }

class ContactInfoForm(forms.ModelForm):
    class Meta:
        model = ContactInfo
        fields = '__all__'
        labels = {
            'address': "Manzil",
            'phone_number': "Telefon raqami",
            'email': "Elektron pochta",
            'facebook_link': "Facebook havolasi",
            'instagram_link': "Instagram havolasi",
            'telegram_link': "Telegram havolasi",
            'is_active': "Aktiv",
        }
        error_messages = {
            'address': {
                'required': "Manzilni kiritishingiz shart.",
            },
            'phone_number': {
                'required': "Telefon raqamini kiritishingiz shart.",
            },
        }