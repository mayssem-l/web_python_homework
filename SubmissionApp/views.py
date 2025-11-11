from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Submission
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponseForbidden
from .forms import SubmissionForm

# Create your views here.
class ListSubmissions(LoginRequiredMixin, ListView):
    model = Submission
    context_object_name = "submissions"
    template_name = "submissions/liste.html"

    def get_queryset(self):
        # Toutes les soumissions de l'utilisateur connecté
        queryset = Submission.objects.filter(user=self.request.user).select_related("conference", "user")
        # Si conference_id passé dans l'URL, filtrer
        conference_id = self.kwargs.get("conference_id")
        if conference_id:
            queryset = queryset.filter(conference_id=conference_id)
        return queryset
class SubmissionDetail(LoginRequiredMixin, DetailView):
    model = Submission
    context_object_name = "submission"
    template_name = "submissions/detail.html"
    
class SubmissionCreate(LoginRequiredMixin,CreateView):
    model= Submission
    template_name ="submissions/form.html"
    #fields = "__all__"
    form_class =SubmissionForm
    success_url = reverse_lazy("liste_submissions")
    
    def form_valid(self, form):
        form.instance.user = self.request.user  # lier la soumission à l'utilisateur connecté
        print("Utilisateur assigné :", form.instance.user)
        return super().form_valid(form)

class SubmissionUpdate(LoginRequiredMixin,UpdateView):
    model =Submission
    template_name="submissions/form.html"
    #fields="__all__"
    form_class =SubmissionForm
    success_url=reverse_lazy("liste_submissions")
    def get_queryset(self):
        # L'utilisateur ne peut modifier que ses propres soumissions
        return Submission.objects.filter(user=self.request.user)

    def dispatch(self, request, *args, **kwargs):
        """
        Empêche la modification d'une soumission acceptée ou rejetée.
        """
        submission = self.get_object()
        if submission.status in ["accepted", "rejected"]:
            return HttpResponseForbidden("❌ Cette soumission ne peut plus être modifiée (acceptée ou rejetée).")
        return super().dispatch(request, *args, **kwargs)
    
