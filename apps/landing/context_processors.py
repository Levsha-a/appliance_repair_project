from django.conf import settings

def company_info(request):
    """Add company information to all templates"""
    return {
        'COMPANY_NAME': settings.COMPANY_NAME if hasattr(settings, 'COMPANY_NAME') else 'USA Appliance Repair',
        'COMPANY_PHONE': settings.COMPANY_PHONE if hasattr(settings, 'COMPANY_PHONE') else '+1 (234) 567-890',
        'COMPANY_EMAIL': settings.COMPANY_EMAIL if hasattr(settings, 'COMPANY_EMAIL') else 'info@usaappliancerepair.com',
        'COMPANY_ADDRESS': settings.COMPANY_ADDRESS if hasattr(settings, 'COMPANY_ADDRESS') else '123 Repair St, New York, NY 10001',
        'FACEBOOK_URL': settings.FACEBOOK_URL if hasattr(settings, 'FACEBOOK_URL') else '#',
        'TWITTER_URL': settings.TWITTER_URL if hasattr(settings, 'TWITTER_URL') else '#',
        'INSTAGRAM_URL': settings.INSTAGRAM_URL if hasattr(settings, 'INSTAGRAM_URL') else '#',
        'LINKEDIN_URL': settings.LINKEDIN_URL if hasattr(settings, 'LINKEDIN_URL') else '#',
    }