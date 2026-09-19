from uuid import uuid4

from django.apps import apps

""" 
  Script to generate UUIDs. useful for transitioning from autonumber pk to UUID pk.
  Not integrated into main menu since this is a one-off type of situation.
"""

TARGET_MODELS=['Address','Basics', 'Education','Highlight','Keyword','Skill','Organization','OrgAddress','Contact', 'Job']

def run():
  #only for Core app at this time
  for model in TARGET_MODELS:
    Model=apps.get_model('core', model)
    for row in Model.objects.all():
      row.pk_uuid=uuid4()
      row.save(update_fields=['pk_uuid'])