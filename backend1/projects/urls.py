from django.contrib import admin
from .views import ProjectListCreate, ProjectRetrieveUpdateDestroy
from django.urls import path,include
from api.views import *


urlpatterns = [
  path('project/', ProjectListCreate.as_view(), name='project-list-create'),
  path('project/<int:pk>/', ProjectRetrieveUpdateDestroy.as_view(), name='project-detail'),
  path("teammembers/",TeamMemberListCreate.as_view()),
  
]
