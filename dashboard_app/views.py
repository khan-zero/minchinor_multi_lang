from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .forms import (
    DashboardUserCreationForm, HeroSectionForm, ProfessionForm, NewsForm,
    AboutUsForm, AdvantageForm, ContactInfoForm, ProfessionCategoryForm
)
from kolej_app.models import (
    HeroSection, Profession, News, AboutUs, Advantage, ContactInfo, Registration, ProfessionCategory
)

class CustomLoginRequiredMixin(LoginRequiredMixin):
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        if not request.user.is_staff:
            messages.error(request, "Sizda ushbu sahifaga kirish uchun ruxsat yo'q.")
            return redirect('dashboard:dashboard_home')
        return super().dispatch(request, *args, **kwargs)

def dashboard_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Xush kelibsiz, {user.username}!")
            return redirect('dashboard:dashboard_home')
        else:
            messages.error(request, "Login yoki parol noto'g'ri.")
    else:
        form = AuthenticationForm()
    return render(request, 'dashboard_app/login.html', {'form': form})

@login_required
def dashboard_logout(request):
    logout(request)
    messages.info(request, "Siz tizimdan chiqdingiz.")
    return redirect('dashboard:dashboard_login')

@login_required
def dashboard_home(request):
    return render(request, 'dashboard_app/home.html')

class UserListView(CustomLoginRequiredMixin, ListView):
    model = User
    template_name = 'dashboard_app/user_list.html'
    context_object_name = 'users'

class CreateDashboardUserView(CustomLoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = User
    form_class = DashboardUserCreationForm
    template_name = 'dashboard_app/create_user.html'
    success_url = reverse_lazy('dashboard:create_dashboard_user')
    success_message = "Yangi foydalanuvchi muvaffaqiyatli yaratildi!"

    def form_invalid(self, form):
        messages.error(self.request, "Foydalanuvchi yaratishda xatolik yuz berdi.")
        return super().form_invalid(form)


# HeroSection Views
class HeroSectionListView(CustomLoginRequiredMixin, ListView):
    model = HeroSection
    template_name = 'dashboard_app/hero_section_list.html'
    context_object_name = 'hero_sections'

class HeroSectionCreateView(CustomLoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = HeroSection
    form_class = HeroSectionForm
    template_name = 'dashboard_app/hero_section_form.html'
    success_url = reverse_lazy('dashboard:hero_section_list')
    success_message = "Hero Section muvaffaqiyatli yaratildi!"

    def form_invalid(self, form):
        messages.error(self.request, "Hero Section yaratishda xatolik yuz berdi.")
        return super().form_invalid(form)

class HeroSectionUpdateView(CustomLoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = HeroSection
    form_class = HeroSectionForm
    template_name = 'dashboard_app/hero_section_form.html'
    success_url = reverse_lazy('dashboard:hero_section_list')
    success_message = "Hero Section muvaffaqiyatli yangilandi!"

    def form_invalid(self, form):
        messages.error(self.request, "Hero Section yangilashda xatolik yuz berdi.")
        return super().form_invalid(form)

class HeroSectionDeleteView(CustomLoginRequiredMixin, SuccessMessageMixin, DeleteView):
    model = HeroSection
    template_name = 'dashboard_app/hero_section_confirm_delete.html'
    success_url = reverse_lazy('dashboard:hero_section_list')
    success_message = "Hero Section muvaffaqiyatli o'chirildi!"

# Profession Views
class ProfessionListView(CustomLoginRequiredMixin, ListView):
    model = Profession
    template_name = 'dashboard_app/profession_list.html'
    context_object_name = 'professions'

class ProfessionCreateView(CustomLoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Profession
    form_class = ProfessionForm
    template_name = 'dashboard_app/profession_form.html'
    success_url = reverse_lazy('dashboard:profession_list')
    success_message = "Yo'nalish muvaffaqiyatli yaratildi!"

    def form_invalid(self, form):
        messages.error(self.request, "Yo'nalish yaratishda xatolik yuz berdi.")
        return super().form_invalid(form)

class ProfessionUpdateView(CustomLoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Profession
    form_class = ProfessionForm
    template_name = 'dashboard_app/profession_form.html'
    success_url = reverse_lazy('dashboard:profession_list')
    success_message = "Yo'nalish muvaffaqiyatli yangilandi!"

    def form_invalid(self, form):
        messages.error(self.request, "Yo'nalish yangilashda xatolik yuz berdi.")
        return super().form_invalid(form)

class ProfessionDeleteView(CustomLoginRequiredMixin, SuccessMessageMixin, DeleteView):
    model = Profession
    template_name = 'dashboard_app/profession_confirm_delete.html'
    success_url = reverse_lazy('dashboard:profession_list')
    success_message = "Yo'nalish muvaffaqiyatli o'chirildi!"

# ProfessionCategory Views
class ProfessionCategoryListView(CustomLoginRequiredMixin, ListView):
    model = ProfessionCategory
    template_name = 'dashboard_app/profession_category_list.html'
    context_object_name = 'categories'

class ProfessionCategoryCreateView(CustomLoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = ProfessionCategory
    form_class = ProfessionCategoryForm
    template_name = 'dashboard_app/profession_category_form.html'
    success_url = reverse_lazy('dashboard:profession_category_list')
    success_message = "Mutaxassislik kategoriyasi muvaffaqiyatli yaratildi!"

    def form_invalid(self, form):
        messages.error(self.request, "Mutaxassislik kategoriyasini yaratishda xatolik yuz berdi.")
        return super().form_invalid(form)

class ProfessionCategoryUpdateView(CustomLoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = ProfessionCategory
    form_class = ProfessionCategoryForm
    template_name = 'dashboard_app/profession_category_form.html'
    success_url = reverse_lazy('dashboard:profession_category_list')
    success_message = "Mutaxassislik kategoriyasi muvaffaqiyatli yangilandi!"

    def form_invalid(self, form):
        messages.error(self.request, "Mutaxassislik kategoriyasini yangilashda xatolik yuz berdi.")
        return super().form_invalid(form)

class ProfessionCategoryDeleteView(CustomLoginRequiredMixin, SuccessMessageMixin, DeleteView):
    model = ProfessionCategory
    template_name = 'dashboard_app/profession_category_confirm_delete.html'
    success_url = reverse_lazy('dashboard:profession_category_list')
    success_message = "Mutaxassislik kategoriyasi muvaffaqiyatli o'chirildi!"

# News Views
class NewsListView(CustomLoginRequiredMixin, ListView):
    model = News
    template_name = 'dashboard_app/news_list.html'
    context_object_name = 'news_items'

class NewsCreateView(CustomLoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = News
    form_class = NewsForm
    template_name = 'dashboard_app/news_form.html'
    success_url = reverse_lazy('dashboard:news_list')
    success_message = "Yangilik muvaffaqiyatli yaratildi!"

    def form_invalid(self, form):
        messages.error(self.request, "Yangilik yaratishda xatolik yuz berdi.")
        return super().form_invalid(form)

class NewsUpdateView(CustomLoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = News
    form_class = NewsForm
    template_name = 'dashboard_app/news_form.html'
    success_url = reverse_lazy('dashboard:news_list')
    success_message = "Yangilik muvaffaqiyatli yangilandi!"

    def form_invalid(self, form):
        messages.error(self.request, "Yangilik yangilashda xatolik yuz berdi.")
        return super().form_invalid(form)

class NewsDeleteView(CustomLoginRequiredMixin, SuccessMessageMixin, DeleteView):
    model = News
    template_name = 'dashboard_app/news_confirm_delete.html'
    success_url = reverse_lazy('dashboard:news_list')
    success_message = "Yangilik muvaffaqiyatli o'chirildi!"


# AboutUs Views
class AboutUsListView(CustomLoginRequiredMixin, ListView):
    model = AboutUs
    template_name = 'dashboard_app/about_us_list.html'
    context_object_name = 'about_us_items'

class AboutUsCreateView(CustomLoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = AboutUs
    form_class = AboutUsForm
    template_name = 'dashboard_app/about_us_form.html'
    success_url = reverse_lazy('dashboard:about_us_list')
    success_message = "'Biz haqimizda' ma'lumoti muvaffaqiyatli yaratildi!"

    def form_invalid(self, form):
        messages.error(self.request, "'Biz haqimizda' ma'lumotini yaratishda xatolik yuz berdi.")
        return super().form_invalid(form)

class AboutUsUpdateView(CustomLoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = AboutUs
    form_class = AboutUsForm
    template_name = 'dashboard_app/about_us_form.html'
    success_url = reverse_lazy('dashboard:about_us_list')
    success_message = "'Biz haqimizda' ma'lumoti muvaffaqiyatli yangilandi!"

    def form_invalid(self, form):
        messages.error(self.request, "'Biz haqimizda' ma'lumotini yangilashda xatolik yuz berdi.")
        return super().form_invalid(form)

class AboutUsDeleteView(CustomLoginRequiredMixin, SuccessMessageMixin, DeleteView):
    model = AboutUs
    template_name = 'dashboard_app/about_us_confirm_delete.html'
    success_url = reverse_lazy('dashboard:about_us_list')
    success_message = "'Biz haqimizda' ma'lumoti muvaffaqiyatli o'chirildi!"

# Advantage Views
class AdvantageListView(CustomLoginRequiredMixin, ListView):
    model = Advantage
    template_name = 'dashboard_app/advantage_list.html'
    context_object_name = 'advantages'

class AdvantageCreateView(CustomLoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Advantage
    form_class = AdvantageForm
    template_name = 'dashboard_app/advantage_form.html'
    success_url = reverse_lazy('dashboard:advantage_list')
    success_message = "Afzallik muvaffaqiyatli yaratildi!"

    def form_invalid(self, form):
        messages.error(self.request, "Afzallik yaratishda xatolik yuz berdi.")
        return super().form_invalid(form)

class AdvantageUpdateView(CustomLoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Advantage
    form_class = AdvantageForm
    template_name = 'dashboard_app/advantage_form.html'
    success_url = reverse_lazy('dashboard:advantage_list')
    success_message = "Afzallik muvaffaqiyatli yangilandi!"

    def form_invalid(self, form):
        messages.error(self.request, "Afzallik yangilashda xatolik yuz berdi.")
        return super().form_invalid(form)

class AdvantageDeleteView(CustomLoginRequiredMixin, SuccessMessageMixin, DeleteView):
    model = Advantage
    template_name = 'dashboard_app/advantage_confirm_delete.html'
    success_url = reverse_lazy('dashboard:advantage_list')
    success_message = "Afzallik muvaffaqiyatli o'chirildi!"

# ContactInfo Views
class ContactInfoListView(CustomLoginRequiredMixin, ListView):
    model = ContactInfo
    template_name = 'dashboard_app/contact_info_list.html'
    context_object_name = 'contact_info_items'

class ContactInfoCreateView(CustomLoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = ContactInfo
    form_class = ContactInfoForm
    template_name = 'dashboard_app/contact_info_form.html'
    success_url = reverse_lazy('dashboard:contact_info_list')
    success_message = "Aloqa ma'lumoti muvaffaqiyatli yaratildi!"

    def form_invalid(self, form):
        messages.error(self.request, "Aloqa ma'lumotini yaratishda xatolik yuz berdi.")
        return super().form_invalid(form)

class ContactInfoUpdateView(CustomLoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = ContactInfo
    form_class = ContactInfoForm
    template_name = 'dashboard_app/contact_info_form.html'
    success_url = reverse_lazy('dashboard:contact_info_list')
    success_message = "Aloqa ma'lumoti muvaffaqiyatli yangilandi!"

    def form_invalid(self, form):
        messages.error(self.request, "Aloqa ma'lumotini yangilashda xatolik yuz berdi.")
        return super().form_invalid(form)

class ContactInfoDeleteView(CustomLoginRequiredMixin, SuccessMessageMixin, DeleteView):
    model = ContactInfo
    template_name = 'dashboard_app/contact_info_confirm_delete.html'
    success_url = reverse_lazy('dashboard:contact_info_list')
    success_message = "Aloqa ma'lumoti muvaffaqiyatli o'chirildi!"


# Registration View
class RegistrationListView(CustomLoginRequiredMixin, ListView):
    model = Registration
    template_name = 'dashboard_app/registration_list.html'
    context_object_name = 'registrations'

