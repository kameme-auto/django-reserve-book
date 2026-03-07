from django.urls import path

from . import views

app_name = 'reservation'

urlpatterns = [
    path('', views.ReservationListView.as_view(), name='list'),
    path('create/', views.ReservationCreateView.as_view(), name='create'),
    path('<int:pk>/', views.ReservationDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', views.ReservationUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', views.ReservationDeleteView.as_view(), name='delete'),
    path('<int:pk>/status/', views.ReservationStatusView.as_view(), name='status'),
    path('calendar/', views.CalendarView.as_view(), name='calendar'),
    path('api/reservations/', views.ReservationApiView.as_view(), name='api_reservations'),
]
