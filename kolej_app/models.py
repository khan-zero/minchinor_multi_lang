from django.db import models
from django.utils.text import slugify

class ActiveSingletonManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_active=True)

class HeroSection(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    button_text = models.CharField(max_length=50)
    button_url = models.URLField()
    image = models.ImageField(upload_to='hero_images/')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Hero Section"
        verbose_name_plural = "Hero Sections"

class ProfessionCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Profession Category"
        verbose_name_plural = "Profession Categories"

class Profession(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=10)
    category = models.ForeignKey(ProfessionCategory, on_delete=models.CASCADE, related_name='professions')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Profession"
        verbose_name_plural = "Professions"

class News(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    pub_date = models.DateTimeField(auto_now_add=True)
    slug = models.SlugField(max_length=200, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        
        # Ensure slug uniqueness
        original_slug = self.slug
        num = 1
        while News.objects.filter(slug=self.slug).exists():
            self.slug = f"{original_slug}-{num}"
            num += 1

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "News"
        verbose_name_plural = "News"
        ordering = ['-pub_date']

class AboutUs(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='about_us_images/', blank=True, null=True)
    is_active = models.BooleanField(default=False)

    objects = models.Manager() # Default manager
    active_objects = ActiveSingletonManager() # Custom manager for active instances

    def save(self, *args, **kwargs):
        if self.is_active:
            # Deactivate all other AboutUs instances using the default manager
            AboutUs.objects.exclude(pk=self.pk).update(is_active=False)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "About Us"
        verbose_name_plural = "About Us"

class Advantage(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=10) # For emoji or simple icon class

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Advantage"
        verbose_name_plural = "Advantages"

class ContactInfo(models.Model):
    address = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    facebook_link = models.URLField(blank=True, null=True)
    instagram_link = models.URLField(blank=True, null=True)
    telegram_link = models.URLField(blank=True, null=True)
    is_active = models.BooleanField(default=False)

    objects = models.Manager() # Default manager
    active_objects = ActiveSingletonManager() # Custom manager for active instances

    def save(self, *args, **kwargs):
        if self.is_active:
            ContactInfo.objects.exclude(pk=self.pk).update(is_active=False)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Contact Info ({self.address})"

    class Meta:
        verbose_name = "Contact Info"
        verbose_name_plural = "Contact Info"

class Registration(models.Model):
    full_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    message = models.TextField(blank=True, null=True)
    registration_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = "Registration"
        verbose_name_plural = "Registrations"
