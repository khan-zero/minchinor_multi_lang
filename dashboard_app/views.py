from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from .forms import (
    DashboardUserCreationForm, HeroSectionForm, ProfessionForm, NewsForm,
    AboutUsForm, AdvantageForm, ContactInfoForm, ProfessionCategoryForm
)
from kolej_app.models import (
    HeroSection, Profession, News, AboutUs, Advantage, ContactInfo, Registration, ProfessionCategory
)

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

def is_superuser(user):
    return user.is_superuser

@login_required
def dashboard_home(request):
    return render(request, 'dashboard_app/home.html')

@user_passes_test(is_superuser)
@login_required
def user_list(request):
    users = User.objects.all()
    return render(request, 'dashboard_app/user_list.html', {'users': users})

@user_passes_test(is_superuser)
@login_required
def create_dashboard_user(request):
    if request.method == 'POST':
        form = DashboardUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Yangi foydalanuvchi muvaffaqiyatli yaratildi!")
            return redirect('dashboard:create_dashboard_user')
        else:
            messages.error(request, "Foydalanuvchi yaratishda xatolik yuz berdi.")
    else:
        form = DashboardUserCreationForm()
    return render(request, 'dashboard_app/create_user.html', {'form': form})

# HeroSection Views
@login_required
def hero_section_list(request):
    hero_sections = HeroSection.objects.all()
    return render(request, 'dashboard_app/hero_section_list.html', {'hero_sections': hero_sections})

@login_required
def hero_section_create(request):
    if request.method == 'POST':
        form = HeroSectionForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Hero Section muvaffaqiyatli yaratildi!")
            return redirect('dashboard:hero_section_list')
        else:
            messages.error(request, "Hero Section yaratishda xatolik yuz berdi.")
    else:
        form = HeroSectionForm()
    return render(request, 'dashboard_app/hero_section_form.html', {'form': form})

@login_required
def hero_section_update(request, pk):
    hero_section = get_object_or_404(HeroSection, pk=pk)
    if request.method == 'POST':
        form = HeroSectionForm(request.POST, request.FILES, instance=hero_section)
        if form.is_valid():
            form.save()
            messages.success(request, "Hero Section muvaffaqiyatli yangilandi!")
            return redirect('dashboard:hero_section_list')
        else:
            messages.error(request, "Hero Section yangilashda xatolik yuz berdi.")
    else:
        form = HeroSectionForm(instance=hero_section)
    return render(request, 'dashboard_app/hero_section_form.html', {'form': form})

@login_required
def hero_section_delete(request, pk):
    hero_section = get_object_or_404(HeroSection, pk=pk)
    if request.method == 'POST':
        hero_section.delete()
        messages.success(request, "Hero Section muvaffaqiyatli o'chirildi!")
        return redirect('dashboard:hero_section_list')
    return render(request, 'dashboard_app/hero_section_confirm_delete.html', {'hero_section': hero_section})

# Profession Views
@login_required
def profession_list(request):
    professions = Profession.objects.all()
    return render(request, 'dashboard_app/profession_list.html', {'professions': professions})

@login_required
def profession_create(request):
    if request.method == 'POST':
        form = ProfessionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Yo'nalish muvaffaqiyatli yaratildi!")
            return redirect('dashboard:profession_list')
        else:
            messages.error(request, "Yo'nalish yaratishda xatolik yuz berdi.")
    else:
        form = ProfessionForm()
    return render(request, 'dashboard_app/profession_form.html', {'form': form})

@login_required
def profession_update(request, pk):
    profession = get_object_or_404(Profession, pk=pk)
    if request.method == 'POST':
        form = ProfessionForm(request.POST, instance=profession)
        if form.is_valid():
            form.save()
            messages.success(request, "Yo'nalish muvaffaqiyatli yangilandi!")
            return redirect('dashboard:profession_list')
        else:
            messages.error(request, "Yo'nalish yangilashda xatolik yuz berdi.")
    else:
        form = ProfessionForm(instance=profession)
    return render(request, 'dashboard_app/profession_form.html', {'form': form})

@login_required
def profession_delete(request, pk):
    profession = get_object_or_404(Profession, pk=pk)
    if request.method == 'POST':
        profession.delete()
        messages.success(request, "Yo'nalish muvaffaqiyatli o'chirildi!")
        return redirect('dashboard:profession_list')
    return render(request, 'dashboard_app/profession_confirm_delete.html', {'profession': profession})

# ProfessionCategory Views
@login_required
def profession_category_list(request):
    categories = ProfessionCategory.objects.all()
    return render(request, 'dashboard_app/profession_category_list.html', {'categories': categories})

@login_required
def profession_category_create(request):
    if request.method == 'POST':
        form = ProfessionCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Mutaxassislik kategoriyasi muvaffaqiyatli yaratildi!")
            return redirect('dashboard:profession_category_list')
        else:
            messages.error(request, "Mutaxassislik kategoriyasini yaratishda xatolik yuz berdi.")
    else:
        form = ProfessionCategoryForm()
    return render(request, 'dashboard_app/profession_category_form.html', {'form': form})

@login_required
def profession_category_update(request, pk):
    category = get_object_or_404(ProfessionCategory, pk=pk)
    if request.method == 'POST':
        form = ProfessionCategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, "Mutaxassislik kategoriyasi muvaffaqiyatli yangilandi!")
            return redirect('dashboard:profession_category_list')
        else:
            messages.error(request, "Mutaxassislik kategoriyasini yangilashda xatolik yuz berdi.")
    else:
        form = ProfessionCategoryForm(instance=category)
    return render(request, 'dashboard_app/profession_category_form.html', {'form': form})

@login_required
def profession_category_delete(request, pk):
    category = get_object_or_404(ProfessionCategory, pk=pk)
    if request.method == 'POST':
        category.delete()
        messages.success(request, "Mutaxassislik kategoriyasi muvaffaqiyatli o'chirildi!")
        return redirect('dashboard:profession_category_list')
    return render(request, 'dashboard_app/profession_category_confirm_delete.html', {'category': category})

# News Views
@login_required
def news_list(request):
    news_items = News.objects.all()
    return render(request, 'dashboard_app/news_list.html', {'news_items': news_items})

@login_required
def news_create(request):
    if request.method == 'POST':
        form = NewsForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Yangilik muvaffaqiyatli yaratildi!")
            return redirect('dashboard:news_list')
        else:
            messages.error(request, "Yangilik yaratishda xatolik yuz berdi.")
    else:
        form = NewsForm()
    return render(request, 'dashboard_app/news_form.html', {'form': form})

@login_required
def news_update(request, pk):
    news_item = get_object_or_404(News, pk=pk)
    if request.method == 'POST':
        form = NewsForm(request.POST, instance=news_item)
        if form.is_valid():
            form.save()
            messages.success(request, "Yangilik muvaffaqiyatli yangilandi!")
            return redirect('dashboard:news_list')
        else:
            messages.error(request, "Yangilik yangilashda xatolik yuz berdi.")
    else:
        form = NewsForm(instance=news_item)
    return render(request, 'dashboard_app/news_form.html', {'form': form})

@login_required
def news_delete(request, pk):
    news_item = get_object_or_404(News, pk=pk)
    if request.method == 'POST':
        news_item.delete()
        messages.success(request, "Yangilik muvaffaqiyatli o'chirildi!")
        return redirect('dashboard:news_list')
    return render(request, 'dashboard_app/news_confirm_delete.html', {'news_item': news_item})

# AboutUs Views
@login_required
def about_us_list(request):
    about_us_items = AboutUs.objects.all()
    return render(request, 'dashboard_app/about_us_list.html', {'about_us_items': about_us_items})

@login_required
def about_us_create(request):
    if request.method == 'POST':
        form = AboutUsForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "'Biz haqimizda' ma'lumoti muvaffaqiyatli yaratildi!")
            return redirect('dashboard:about_us_list')
        else:
            messages.error(request, "'Biz haqimizda' ma'lumotini yaratishda xatolik yuz berdi.")
    else:
        form = AboutUsForm()
    return render(request, 'dashboard_app/about_us_form.html', {'form': form})

@login_required
def about_us_update(request, pk):
    about_us_item = get_object_or_404(AboutUs, pk=pk)
    if request.method == 'POST':
        form = AboutUsForm(request.POST, request.FILES, instance=about_us_item)
        if form.is_valid():
            form.save()
            messages.success(request, "'Biz haqimizda' ma'lumoti muvaffaqiyatli yangilandi!")
            return redirect('dashboard:about_us_list')
        else:
            messages.error(request, "'Biz haqimizda' ma'lumotini yangilashda xatolik yuz berdi.")
    else:
        form = AboutUsForm(instance=about_us_item)
    return render(request, 'dashboard_app/about_us_form.html', {'form': form})

@login_required
def about_us_delete(request, pk):
    about_us_item = get_object_or_404(AboutUs, pk=pk)
    if request.method == 'POST':
        about_us_item.delete()
        messages.success(request, "'Biz haqimizda' ma'lumoti muvaffaqiyatli o'chirildi!")
        return redirect('dashboard:about_us_list')
    return render(request, 'dashboard_app/about_us_confirm_delete.html', {'about_us_item': about_us_item})

# Advantage Views
@login_required
def advantage_list(request):
    advantages = Advantage.objects.all()
    return render(request, 'dashboard_app/advantage_list.html', {'advantages': advantages})

@login_required
def advantage_create(request):
    if request.method == 'POST':
        form = AdvantageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Afzallik muvaffaqiyatli yaratildi!")
            return redirect('dashboard:advantage_list')
        else:
            messages.error(request, "Afzallik yaratishda xatolik yuz berdi.")
    else:
        form = AdvantageForm()
    return render(request, 'dashboard_app/advantage_form.html', {'form': form})

@login_required
def advantage_update(request, pk):
    advantage = get_object_or_404(Advantage, pk=pk)
    if request.method == 'POST':
        form = AdvantageForm(request.POST, instance=advantage)
        if form.is_valid():
            form.save()
            messages.success(request, "Afzallik muvaffaqiyatli yangilandi!")
            return redirect('dashboard:advantage_list')
        else:
            messages.error(request, "Afzallik yangilashda xatolik yuz berdi.")
    else:
        form = AdvantageForm(instance=advantage)
    return render(request, 'dashboard_app/advantage_form.html', {'form': form})

@login_required
def advantage_delete(request, pk):
    advantage = get_object_or_404(Advantage, pk=pk)
    if request.method == 'POST':
        advantage.delete()
        messages.success(request, "Afzallik muvaffaqiyatli o'chirildi!")
        return redirect('dashboard:advantage_list')
    return render(request, 'dashboard_app/advantage_confirm_delete.html', {'advantage': advantage})

# ContactInfo Views
@login_required
def contact_info_list(request):
    contact_info_items = ContactInfo.objects.all()
    return render(request, 'dashboard_app/contact_info_list.html', {'contact_info_items': contact_info_items})

@login_required
def contact_info_create(request):
    if request.method == 'POST':
        form = ContactInfoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Aloqa ma'lumoti muvaffaqiyatli yaratildi!")
            return redirect('dashboard:contact_info_list')
        else:
            messages.error(request, "Aloqa ma'lumotini yaratishda xatolik yuz berdi.")
    else:
        form = ContactInfoForm()
    return render(request, 'dashboard_app/contact_info_form.html', {'form': form})

@login_required
def contact_info_update(request, pk):
    contact_info_item = get_object_or_404(ContactInfo, pk=pk)
    if request.method == 'POST':
        form = ContactInfoForm(request.POST, instance=contact_info_item)
        if form.is_valid():
            form.save()
            messages.success(request, "Aloqa ma'lumoti muvaffaqiyatli yangilandi!")
            return redirect('dashboard:contact_info_list')
        else:
            messages.error(request, "Aloqa ma'lumotini yangilashda xatolik yuz berdi.")
    else:
        form = ContactInfoForm(instance=contact_info_item)
    return render(request, 'dashboard_app/contact_info_form.html', {'form': form})

@login_required
def contact_info_delete(request, pk):
    contact_info_item = get_object_or_404(ContactInfo, pk=pk)
    if request.method == 'POST':
        contact_info_item.delete()
        messages.success(request, "Aloqa ma'lumoti muvaffaqiyatli o'chirildi!")
        return redirect('dashboard:contact_info_list')
    return render(request, 'dashboard_app/contact_info_confirm_delete.html', {'contact_info_item': contact_info_item})

# Registration View
@login_required
def registration_list(request):
    registrations = Registration.objects.all()
    return render(request, 'dashboard_app/registration_list.html', {'registrations': registrations})

# ProfessionCategory Views
@login_required
def profession_category_list(request):
    categories = ProfessionCategory.objects.all()
    return render(request, 'dashboard_app/profession_category_list.html', {'categories': categories})

@login_required
def profession_category_create(request):
    if request.method == 'POST':
        form = ProfessionCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Mutaxassislik kategoriyasi muvaffaqiyatli yaratildi!")
            return redirect('dashboard:profession_category_list')
        else:
            messages.error(request, "Mutaxassislik kategoriyasini yaratishda xatolik yuz berdi.")
    else:
        form = ProfessionCategoryForm()
    return render(request, 'dashboard_app/profession_category_form.html', {'form': form})

@login_required
def profession_category_update(request, pk):
    category = get_object_or_404(ProfessionCategory, pk=pk)
    if request.method == 'POST':
        form = ProfessionCategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, "Mutaxassislik kategoriyasi muvaffaqiyatli yangilandi!")
            return redirect('dashboard:profession_category_list')
        else:
            messages.error(request, "Mutaxassislik kategoriyasini yangilashda xatolik yuz berdi.")
    else:
        form = ProfessionCategoryForm(instance=category)
    return render(request, 'dashboard_app/profession_category_form.html', {'form': form})

@login_required
def profession_category_delete(request, pk):
    category = get_object_or_404(ProfessionCategory, pk=pk)
    if request.method == 'POST':
        category.delete()
        messages.success(request, "Mutaxassislik kategoriyasi muvaffaqiyatli o'chirildi!")
        return redirect('dashboard:profession_category_list')
    return render(request, 'dashboard_app/profession_category_confirm_delete.html', {'category': category})
