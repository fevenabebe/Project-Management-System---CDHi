# events/urls.py
from django.urls import path
from .views import EventListCreate, EventRetrieveUpdateDestroy, NotificationListCreate, NotificationRetrieveUpdateDestroy

urlpatterns = [
    path('events/', EventListCreate.as_view()),
    path('events/<int:pk>/', EventRetrieveUpdateDestroy.as_view()),
    path('notifications/', NotificationListCreate.as_view()),
    path('notifications/<int:pk>/', NotificationRetrieveUpdateDestroy.as_view()),
]
