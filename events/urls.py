from django.urls import path
from . import views

urlpatterns = [
    path('events/', views.event_list),
    path('events/<int:event_id>/', views.event_detail),
    path('events/<int:event_id>/register/', views.register_event),
    path('my-registrations/', views.my_registrations),
    path('events/<int:event_id>/cancel/', views.cancel_registration),
]
