from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from django.core.validators import FileExtensionValidator
import uuid
def generate_submission_id():
    return "SUB-"+uuid.uuid4().hex[:8].upper()
def validate_keywords(value):
    keywords =[k.strip() for k in value.split(',') if k.strip()]
    if len(keywords)>10:
        raise ValidationError("Vous ne pouvez pas entrer plus de 10 mots-clés.")
# Create your models here.
class Submission(models.Model):
    submission_id = models.CharField(primary_key=True, unique = True, editable = False, max_length=255)
    title = models.CharField(max_length=255)
    abstract = models.TextField()
    keywords = models.CharField(max_length=255, validators=[validate_keywords], help_text="Entrez les mots-clés séparés par des virgules. Maximum 10 mots-clés.")
    file_validator=FileExtensionValidator(allowed_extensions=['pdf'], message="Le fichier doit être au format PDF.")
    paper = models.FileField(upload_to='papers/', validators=[file_validator])
    Status = [
        ("submitted", "Submitted"),
        ("under_review", "Under Review"),
        ("accepted", "Accepted"),
        ("rejected", "Rejected"),
    ]
    status = models.CharField(max_length=20, choices=Status, default="submitted")
    sumbission_date = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    payed = models.BooleanField(default=False)
    user = models.ForeignKey("UserApp.User", on_delete=models.CASCADE, related_name="submissions")
    conference = models.ForeignKey("ConferenceApp.Conference", on_delete=models.CASCADE, related_name="submissions")
    def save(self, *args, **kwargs):
        if not self.submission_id:
            new_id = generate_submission_id()
            while Submission.objects.filter(submission_id=new_id).exists():
                new_id = generate_submission_id()
            self.submission_id = new_id
            if 'user' in kwargs:
                self.user = kwargs.pop('user')
        # Appel de clean() avant la sauvegarde
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.submission_id} - {self.title}"
    def clean(self):
        
        if not hasattr(self, "user") or self.user is None:
            return  
        # if not self.user:
        #     return  # si user pas encore assigné, on skip la validation
        """Validation personnalisée pour les soumissions."""
        if self.conference.start_date <= timezone.now().date():
            raise ValidationError("Vous ne pouvez soumettre que pour des conférences à venir.")

        today = timezone.now().date()
        submissions_today = Submission.objects.filter(
            user=self.user,
            sumbission_date__date=today
        ).exclude(pk=self.pk).count()  # exclude self (utile en cas de modification)

        if submissions_today >= 4:
            raise ValidationError("Vous avez déjà soumis 3 conférences aujourd'hui. Limite atteinte.")