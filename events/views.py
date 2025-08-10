from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from .models import Event, Registration
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
import json

def event_list(request):
    events = Event.objects.all().values()
    return JsonResponse(list(events), safe=False)

def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    return JsonResponse({
        "title": event.title,
        "description": event.description,
        "location": event.location,
        "date": event.date
    })

@csrf_exempt
@login_required
def register_event(request, event_id):
    if request.method == 'POST':
        event = get_object_or_404(Event, id=event_id)
        registration, created = Registration.objects.get_or_create(user=request.user, event=event)
        if created:
            return JsonResponse({"message": "Registered successfully"})
        return JsonResponse({"message": "Already registered"})

@login_required
def my_registrations(request):
    regs = Registration.objects.filter(user=request.user).select_related('event')
    data = [{"event": reg.event.title, "date": reg.event.date} for reg in regs]
    return JsonResponse(data, safe=False)

@csrf_exempt
@login_required
def cancel_registration(request, event_id):
    if request.method == 'DELETE':
        reg = Registration.objects.filter(user=request.user, event_id=event_id)
        if reg.exists():
            reg.delete()
            return JsonResponse({"message": "Registration cancelled"})
        return JsonResponse({"message": "No registration found"})
