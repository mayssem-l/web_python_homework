from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
#fonction de validation
import uuid
def generate_user_id():
    return "USER"+uuid.uuid4().hex[:4].upper()
def verify_email(email):
    domaines=["esprit.tn","seasame.com","tek.tn","central.net"]
    email_domaine=email.split("@")[1]
    if email_domaine not in domaines:
        raise ValidationError("l'email est invalide et doit appartenir à un domaine universitaire privé")
name_validator = RegexValidator(
    regex=r'^[a-zA-Z\s-]+$',
    message="ce champs ne doit contenir que des lettres et des espaces "
)
# Create your models here.

class User(AbstractUser):
    user_id = models.CharField(max_length=255, primary_key = True, unique = True, editable = False)
    first_name = models.CharField(max_length = 255, validators=[name_validator])
    last_name = models.CharField(max_length = 255, validators=[name_validator])
    Roles = [
        ("participant", "participant"),
        ("committee", "organizing committee member"),
    ]
    role = models.CharField(max_length = 255, choices = Roles, default = "participant")
    affiliation = models.CharField(max_length = 255)
    email = models.EmailField (unique = True, validators=[verify_email])
    nationality = models.CharField(max_length = 255)
    created_at = models.DateTimeField(auto_now_add = True)
    updated_at = models.DateTimeField(auto_now = True)
    def save(self,*args,**kwargs):
        if not self.user_id:
            newid=generate_user_id()
            while User.objects.filter(user_id=newid).exists():
                newid=generate_user_id()
            self.user_id=newid
        super().save(*args,**kwargs)