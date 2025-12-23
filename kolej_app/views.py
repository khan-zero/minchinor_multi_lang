from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import HeroSection, Profession, News, AboutUs, Advantage, ContactInfo, ProfessionCategory
from .forms import RegistrationForm

def index(request):
    hero_section = HeroSection.objects.first()
    
    # Fetch categories
    modern_category = ProfessionCategory.objects.get(name='Modern')
    technical_category = ProfessionCategory.objects.get(name='Technical')

    modern_professions = Profession.objects.filter(category=modern_category)
    technical_professions = Profession.objects.filter(category=technical_category)
    latest_news = News.objects.all()[:3]  # Get the 3 latest news articles
    context = {
        'hero_section': hero_section,
        'modern_professions': modern_professions,
        'technical_professions': technical_professions,
        'latest_news': latest_news
    }
    return render(request, 'kolej_app/index.html', context)

def about(request):
    about_us_content = AboutUs.objects.filter(is_active=True).first()
    advantages = Advantage.objects.all()
    context = {
        'about_us_content': about_us_content,
        'advantages': advantages
    }
    return render(request, 'kolej_app/about.html', context)

def contact(request):
    contact_info = ContactInfo.objects.filter(is_active=True).first()
    context = {
        'contact_info': contact_info
    }
    return render(request, 'kolej_app/contact.html', context)

def courses(request):
    # Fetch categories
    modern_category = ProfessionCategory.objects.get(name='Modern')
    technical_category = ProfessionCategory.objects.get(name='Technical')

    modern_professions = Profession.objects.filter(category=modern_category)
    technical_professions = Profession.objects.filter(category=technical_category)
    context = {
        'modern_professions': modern_professions,
        'technical_professions': technical_professions
    }
    return render(request, 'kolej_app/courses.html', context)

def news_list(request):
    news = News.objects.all()
    return render(request, 'kolej_app/news.html', {'news': news})

def news_detail(request, slug):
    news_item = get_object_or_404(News, slug=slug)
    return render(request, 'kolej_app/news_detail.html', {'news_item': news_item})

def register_for_college(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Ro'yxatdan o'tish muvaffaqiyatli amalga oshirildi!")
            return redirect('kolej_app:register')
        else:
            messages.error(request, "Ro'yxatdan o'tishda xatolik yuz berdi. Iltimos, ma'lumotlarni to'g'ri kiriting.")
    else:
        form = RegistrationForm()
    return render(request, 'kolej_app/registration.html', {'form': form})