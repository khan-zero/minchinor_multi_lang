from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('login/', views.dashboard_login, name='dashboard_login'),
    path('logout/', views.dashboard_logout, name='dashboard_logout'),
    path('', views.dashboard_home, name='dashboard_home'),
    path('create-user/', views.create_dashboard_user, name='create_dashboard_user'),
    path('users/', views.user_list, name='user_list'),

    # HeroSection URLs
    path('hero-sections/', views.hero_section_list, name='hero_section_list'),
    path('hero-sections/create/', views.hero_section_create, name='hero_section_create'),
    path('hero-sections/<int:pk>/update/', views.hero_section_update, name='hero_section_update'),
    path('hero-sections/<int:pk>/delete/', views.hero_section_delete, name='hero_section_delete'),

    # Profession URLs
    path('professions/', views.profession_list, name='profession_list'),
    path('professions/create/', views.profession_create, name='profession_create'),
    path('professions/<int:pk>/update/', views.profession_update, name='profession_update'),
    path('professions/<int:pk>/delete/', views.profession_delete, name='profession_delete'),

    # ProfessionCategory URLs
    path('profession-categories/', views.profession_category_list, name='profession_category_list'),
    path('profession-categories/create/', views.profession_category_create, name='profession_category_create'),
    path('profession-categories/<int:pk>/update/', views.profession_category_update, name='profession_category_update'),
    path('profession-categories/<int:pk>/delete/', views.profession_category_delete, name='profession_category_delete'),

    # News URLs
    path('news/', views.news_list, name='news_list'),
    path('news/create/', views.news_create, name='news_create'),
    path('news/<int:pk>/update/', views.news_update, name='news_update'),
    path('news/<int:pk>/delete/', views.news_delete, name='news_delete'),

    # AboutUs URLs
    path('about-us/', views.about_us_list, name='about_us_list'),
    path('about-us/create/', views.about_us_create, name='about_us_create'),
    path('about-us/<int:pk>/update/', views.about_us_update, name='about_us_update'),
    path('about-us/<int:pk>/delete/', views.about_us_delete, name='about_us_delete'),

    # Advantage URLs
    path('advantages/', views.advantage_list, name='advantage_list'),
    path('advantages/create/', views.advantage_create, name='advantage_create'),
    path('advantages/<int:pk>/update/', views.advantage_update, name='advantage_update'),
    path('advantages/<int:pk>/delete/', views.advantage_delete, name='advantage_delete'),

    # ContactInfo URLs
    path('contact-info/', views.contact_info_list, name='contact_info_list'),
    path('contact-info/create/', views.contact_info_create, name='contact_info_create'),
    path('contact-info/<int:pk>/update/', views.contact_info_update, name='contact_info_update'),
    path('contact-info/<int:pk>/delete/', views.contact_info_delete, name='contact_info_delete'),

    # Registration URLs
    path('registrations/', views.registration_list, name='registration_list'),
]