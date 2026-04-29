from django import template

register = template.Library()  # регистрируем «библиотеку» тегов и фильтров


@register.filter(name='stars')
def stars(value):
    return int(value) * '⭐'


@register.filter(name='reduce')
def reduce(description, tours):
    min_len = min([len(tour['description']) for tour in tours])
    if len(description) == min_len:
        return description
    return description[:min_len - 3] + '...'
