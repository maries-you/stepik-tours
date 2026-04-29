import random

from django.shortcuts import render
from django.http import Http404

from .data import tours, departures, title, subtitle, description


# Create your views here.
def main_view(request):
    num_of_tours = 6
    random_tours_items = random.sample(list(tours.values()), num_of_tours)
    context = {
        'title': title,
        'subtitle': subtitle,
        'description': description,
        'tours': random_tours_items,
        'departures': departures,
    }
    return render(request, 'index.html', context)


def departure_view(request, departure):
    dep_tours = [tour for tour in tours.values() if tour['departure'] == departure]

    min_cost = min([tour['price'] for tour in dep_tours])
    max_cost = max([tour['price'] for tour in dep_tours])
    min_nights = min([tour['nights'] for tour in dep_tours])
    max_nights = max([tour['nights'] for tour in dep_tours])

    context = {
        'tours': dep_tours,
        'count': len(dep_tours),
        'min_cost': min_cost,
        'min_nights': min_nights,
        'max_cost': max_cost,
        'max_nights': max_nights,
        'verbose_name': departures[departure],
        'departures': departures,
    }
    return render(request, 'departure.html', context)


def tour_view(request, tour_id: int):
    if not tours.get(tour_id, None):
        raise Http404
    tour = tours[tour_id]
    context = {
        'tour': tour,
        'departure_verbose': departures[tour['departure']],
        'departures': departures,
    }
    return render(request, 'tour.html', context)
