from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('trips/', views.TripListView.as_view(), name='trip_list'),
    path('trips/<int:pk>/', views.TripDetailView.as_view(), name='trip_detail'),
    path('trips/<int:trip_id>/book/', views.book_ticket, name='book_ticket'),
    path('trips/<int:trip_id>/edit/', views.edit_trip, name='edit_trip'),
    path('tickets/', views.ticket_list, name='ticket_list'),
    path('tickets/<int:ticket_id>/cancel/', views.cancel_ticket, name='cancel_ticket'),
    path('profile/', views.profile, name='profile'),
    path('register/', views.register, name='register'),
] 