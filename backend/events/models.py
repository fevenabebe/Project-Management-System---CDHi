from django.db import models
from api.models  import Profile,User
from projects.models import Project
from django.utils.timezone  import datetime
from api.models import TeamMember

class Event(models.Model):
  title = models.CharField(max_length=255)
  start = models.DateTimeField(default=datetime.now)
  end = models.DateTimeField(blank=True, null=True)
  all_day = models.BooleanField(default=False)

  def __str__(self):
    return self.title
    