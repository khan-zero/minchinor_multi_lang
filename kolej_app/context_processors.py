from .models import ContactInfo

def contact_info_processor(request):
    contact_info = ContactInfo.objects.filter(is_active=True).first()
    return {'contact_info': contact_info}