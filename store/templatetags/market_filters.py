from django import template

register = template.Library()

@register.filter
def price_uzs(value):
    try:
        num = int(float(value))
        return f"{num:,}".replace(",", " ")
    except (ValueError, TypeError):
        return value

@register.simple_tag(takes_context=True)
def tr_name(context, obj):
    lang = context.get('lang', 'uz')
    if lang == 'ru' and getattr(obj, 'name_ru', ''):
        return obj.name_ru
    if lang == 'en' and getattr(obj, 'name_en', ''):
        return obj.name_en
    if lang == 'ar' and getattr(obj, 'name_ar', ''):
        return obj.name_ar
    return getattr(obj, 'name', '')

@register.simple_tag(takes_context=True)
def tr_desc(context, obj):
    lang = context.get('lang', 'uz')
    if lang == 'ru' and getattr(obj, 'description_ru', ''):
        return obj.description_ru
    if lang == 'en' and getattr(obj, 'description_en', ''):
        return obj.description_en
    if lang == 'ar' and getattr(obj, 'description_ar', ''):
        return obj.description_ar
    return getattr(obj, 'description', '')
