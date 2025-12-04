from django.db import models


class TaskModel(models.Model):
    name: models.CharField = models.CharField(max_length=70)
    description: models.TextField = models.TextField(null=True, blank=True)
    completed: models.BooleanField = models.BooleanField(default=False)

    def __str__(self):
        return self.name
