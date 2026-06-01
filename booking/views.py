from __future__ import annotations

import re

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.urls import reverse
from django.views.generic import ListView, DetailView
from .models import Trip, Ticket, Customer
from .forms import CustomerProfileForm, TicketBookingForm, TripEditForm
from .trip_categories import category_definitions, infer_seasons_for_trip


def _destination_place_parts(destination: str) -> list[str]:
    if not destination:
        return []
    text = destination.replace("，", ",")
    parts = [p.strip() for p in re.split(r"[,;|]", text) if p.strip()]
    return parts if parts else [destination.strip()]


def _numbered_places(parts: list[str]) -> str:
    return " ".join(f"{i + 1}){p}" for i, p in enumerate(parts))


def _trip_detail_extra_context(trip: Trip, request) -> dict:
    """Shared context for trip detail template (TripDetailView and book_ticket)."""
    places = _destination_place_parts(trip.destination)
    if trip.image:
        image_url = request.build_absolute_uri(trip.image.url)
    else:
        image_url = "https://via.placeholder.com/1200x400"
    return {
        "destination_places": places,
        "destination_numbered": _numbered_places(places),
        "trip_detail_payload": {
            "tripId": trip.id,
            "tripName": trip.title,
            "destination": trip.destination,
            "destinationPlaces": ", ".join(places) if places else trip.destination,
            "destinationNumbered": _numbered_places(places),
            "pricePerPerson": float(trip.price),
            "maxParticipants": trip.max_participants,
            "startDate": trip.start_date.isoformat(),
            "endDate": trip.end_date.isoformat(),
            "image": image_url,
        },
    }


def home(request):
    featured_trips = Trip.objects.all()[:3]
    return render(request, 'home.html', {'featured_trips': featured_trips})

class TripListView(ListView):
    model = Trip
    template_name = 'booking/trip_list.html'
    context_object_name = 'trips'

    def get_queryset(self):
        return Trip.objects.all().order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        request = self.request
        trips_payload = []
        for trip in context['trips']:
            days = (trip.end_date - trip.start_date).days + 1
            if trip.image:
                image_url = request.build_absolute_uri(trip.image.url)
            else:
                image_url = 'https://via.placeholder.com/400x200'
            trips_payload.append(
                {
                    'id': trip.id,
                    'title': trip.title,
                    'destination': trip.destination,
                    'description': trip.description,
                    'price': float(trip.price),
                    'days': max(1, days),
                    'image': image_url,
                    'detailUrl': reverse('trip_detail', args=[trip.id]),
                    'seasons': infer_seasons_for_trip(trip),
                }
            )
        context['trips_data'] = trips_payload
        context['category_definitions'] = category_definitions()
        return context

class TripDetailView(DetailView):
    model = Trip
    template_name = 'booking/trip_detail.html'
    context_object_name = 'trip'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(_trip_detail_extra_context(self.object, self.request))
        return context

@login_required
def book_ticket(request, trip_id):
    trip = get_object_or_404(Trip, id=trip_id)
    
    if request.method == 'POST':
        form = TicketBookingForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.trip = trip
            ticket.customer = request.user.customer
            ticket.total_price = trip.price * ticket.number_of_tickets  # Calculate total price
            ticket.save()
            
            messages.success(request, 'Ticket booked successfully!')
            return redirect('ticket_list')
    else:
        form = TicketBookingForm()
    
    ctx = {'trip': trip, 'booking_form': form}
    ctx.update(_trip_detail_extra_context(trip, request))
    return render(request, 'booking/trip_detail.html', ctx)

def ticket_list(request):
    """My Bookings — client-side list from localStorage (see static/js/my_bookings.js)."""
    return render(request, "booking/ticket_list.html")

@login_required
def profile(request):
    if request.method == 'POST':
        form = CustomerProfileForm(request.POST, request.FILES, instance=request.user.customer)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = CustomerProfileForm(instance=request.user.customer)
    return render(request, 'booking/profile.html', {'form': form})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful! Please complete your profile.')
            return redirect('profile')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def ticket_detail(request, pk):
    ticket = get_object_or_404(Ticket, pk=pk, customer=request.user.customer)
    return render(request, 'tickets/ticket_detail.html', {'ticket': ticket})

@login_required
def cancel_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id, customer=request.user.customer)
    if ticket.status == 'pending':
        ticket.status = 'cancelled'
        ticket.save()
        messages.success(request, 'Ticket cancelled successfully!')
    else:
        messages.error(request, 'This ticket cannot be cancelled.')
    return redirect('ticket_list')

def is_admin(user):
    return user.is_staff

@login_required
@user_passes_test(is_admin)
def edit_trip(request, trip_id):
    trip = get_object_or_404(Trip, id=trip_id)
    if request.method == 'POST':
        form = TripEditForm(request.POST, request.FILES, instance=trip)
        if form.is_valid():
            form.save()
            messages.success(request, 'Trip updated successfully!')
            return redirect('trip_detail', trip_id=trip.id)
    else:
        form = TripEditForm(instance=trip)
    return render(request, 'booking/edit_trip.html', {'form': form, 'trip': trip})
