from django.db import models

class Project(models.Model):
    title = models.CharField(max_length=5)
    description = models.TextField(max_length=30)

    def __str__(self):
        return self.title
    