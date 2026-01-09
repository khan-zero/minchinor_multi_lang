from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('login/', views.dashboard_login, name='dashboard_login'),
    path('logout/', views.dashboard_logout, name='dashboard_logout'),
    path('', views.dashboard_home, name='dashboard_home'),
    path('create-user/', views.CreateDashboardUserView.as_view(), name='create_dashboard_user'),
    path('users/', views.UserListView.as_view(), name='user_list'),

    # HeroSection URLs
    path('hero-sections/', views.HeroSectionListView.as_view(), name='hero_section_list'),
    path('hero-sections/create/', views.HeroSectionCreateView.as_view(), name='hero_section_create'),
    path('hero-sections/<int:pk>/update/', views.HeroSectionUpdateView.as_view(), name='hero_section_update'),
    path('hero-sections/<int:pk>/delete/', views.HeroSectionDeleteView.as_view(), name='hero_section_delete'),

    # Profession URLs
    path('professions/', views.ProfessionListView.as_view(), name='profession_list'),
    path('professions/create/', views.ProfessionCreateView.as_view(), name='profession_create'),
    path('professions/<int:pk>/update/', views.ProfessionUpdateView.as_view(), name='profession_update'),
    path('professions/<int:pk>/delete/', views.ProfessionDeleteView.as_view(), name='profession_delete'),

    # ProfessionCategory URLs
    path('profession-categories/', views.ProfessionCategoryListView.as_view(), name='profession_category_list'),
    path('profession-categories/create/', views.ProfessionCategoryCreateView.as_view(), name='profession_category_create'),
    path('profession-categories/<int:pk>/update/', views.ProfessionCategoryUpdateView.as_view(), name='profession_category_update'),
    path('profession-categories/<int:pk>/delete/', views.ProfessionCategoryDeleteView.as_view(), name='profession_category_delete'),

    # News URLs
    path('news/', views.NewsListView.as_view(), name='news_list'),
    path('news/create/', views.NewsCreateView.as_view(), name='news_create'),
    path('news/<int:pk>/update/', views.NewsUpdateView.as_view(), name='news_update'),
    path('news/<int:pk>/delete/', views.NewsDeleteView.as_view(), name='news_delete'),

    # AboutUs URLs
    path('about-us/', views.AboutUsListView.as_view(), name='about_us_list'),
    path('about-us/create/', views.AboutUsCreateView.as_view(), name='about_us_create'),
    path('about-us/<int:pk>/update/', views.AboutUsUpdateView.as_view(), name='about_us_update'),
    path('about-us/<int:pk>/delete/', views.AboutUsDeleteView.as_view(), name='about_us_delete'),

    # Advantage URLs
    path('advantages/', views.AdvantageListView.as_view(), name='advantage_list'),
    path('advantages/create/', views.AdvantageCreateView.as_view(), name='advantage_create'),
    path('advantages/<int:pk>/update/', views.AdvantageUpdateView.as_view(), name='advantage_update'),
    path('advantages/<int:pk>/delete/', views.AdvantageDeleteView.as_view(), name='advantage_delete'),

    # ContactInfo URLs
    path('contact-info/', views.ContactInfoListView.as_view(), name='contact_info_list'),
    path('contact-info/create/', views.ContactInfoCreateView.as_view(), name='contact_info_create'),
    path('contact-info/<int:pk>/update/', views.ContactInfoUpdateView.as_view(), name='contact_info_update'),
    path('contact-info/<int:pk>/delete/', views.ContactInfoDeleteView.as_view(), name='contact_info_delete'),

    # Registration URLs
    path('registrations/', views.RegistrationListView.as_view(), name='registration_list'),
]