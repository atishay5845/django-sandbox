from django.db import models
from django.utils import timezone

# Create your models here.
# 
class SandVariety(models.Model):
  SAND_TYPE_CHOICES = [ #this is a list of tuples where each tuple contains the value and the human-readable name for the choice
    ('River Sand', 'River Sand'),
    ('M-Sand', 'M-Sand'),
    ('Pit Sand', 'Pit Sand'),
    ('Desert Sand', 'Desert Sand'),
  ]
  name = models.CharField(max_length=100)
  image = models.ImageField(upload_to='sand_images/')
  date_added = models.DateTimeField(default=timezone.now)
  type = models.CharField(max_length=20, choices=SAND_TYPE_CHOICES)
