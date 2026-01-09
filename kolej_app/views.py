from django.shortcuts import render, get_object_or_404, redirect, get_list_or_404
from django.contrib import messages
from .models import HeroSection, Profession, News, AboutUs, Advantage, ContactInfo, ProfessionCategory
from .forms import RegistrationForm
from django.utils.translation import activate, get_language
from django.conf import settings
from django.urls import reverse

def set_language(request, language_code):
    if language_code in [lang[0] for lang in settings.LANGUAGES]:
        activate(language_code)
        request.session['django_language'] = language_code
    
    # Redirect always to the home page of the selected language
    # reverse will correctly prepend the language code due to i18n_patterns and activate()
    return redirect(reverse('kolej_app:index'))


def _get_professions_by_category(category_name):
    """
    Fetches a list of professions for a given category name.
    """
    category = get_object_or_404(ProfessionCategory, name=category_name)
    return Profession.objects.filter(category=category)

def index(request):
    hero_section = HeroSection.objects.first()
    
    try:
        modern_professions = _get_professions_by_category('Modern')
        technical_professions = _get_professions_by_category('Technical')
    except ProfessionCategory.DoesNotExist:
        modern_professions = []
        technical_professions = []
        messages.error(request, "Profession categories not found.")

    latest_news = News.objects.all()[:3]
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
    try:
        modern_professions = _get_professions_by_category('Modern')
        technical_professions = _get_professions_by_category('Technical')
    except ProfessionCategory.DoesNotExist:
        modern_professions = []
        technical_professions = []
        messages.error(request, "Profession categories not found.")
        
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
