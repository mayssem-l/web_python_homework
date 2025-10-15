from django.db import models
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
from django.core.validators import MaxLengthValidator
#validateur pour le nom de la conférence
title_validator = RegexValidator(
    regex=r'^[a-zA-Z\s]+$',
    message="le nom de la conférence ne doit contenir que des lettres et des espaces"
)
# Create your models here.
class Conference(models.Model):
    conference_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255, unique=True, validators=[title_validator]) 
    theme = [
        ("AI", "Computer Science & Artificial Intelligence"),
        ("SE", "Science & Engineering"),
        ("SSE","Social Sciences & Education"),
        ("ITH","Interdisciplinary Themes"),
    ]
    theme = models.CharField(max_length=3, choices=theme)
    location = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    description = models.TextField(validators=[
        MaxLengthValidator(30, "La description ne doit pas dépasser 30 caractères.")
    ])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def clean(self):
        if self.start_date > self.end_date:
            raise ValidationError("la date de début de la conférence doit être antérieur à la date fin ")
    def __str__(self):
        return self.name

