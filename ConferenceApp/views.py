from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Conference
from .forms import ConferenceForm
from django.contrib.auth.mixins import LoginRequiredMixin


# Create your views here.
def list_conferences(request):
    conferences_list=Conference.objects.all()
    """retour : liste + page """
    return render(request,"conferences/liste.html", {"liste":conferences_list})

class ConferenceList(ListView):
    model=Conference
    context_object_name="liste"
    template_name="conferences/liste.html"

class ConferenceDetail(DetailView):
    model=Conference
    context_object_name="conference"
    template_name="conferences/details.html"

# class ConferenceCreate(CreateView):
#     model=Conference
#     fields="__all__"
#     template_name="conferences/form.html"
#     success_url = reverse_lazy("liste_conferences")
# class UpdateConferenceView(UpdateView):
#     model = Conference
#     fields = ["name", "theme", "description", "location", "start_date", "end_date"]
#     template_name = "conferences/form.html"
#     success_url = reverse_lazy("liste_conferences")
# class DeleteConferenceView(DeleteView):
#     model = Conference
#     template_name = "conferences/confirm_delete.html"
#     success_url = reverse_lazy("liste_conferences")


# Create your views here.
# class ConferenceUpdate(UpdateView):
#     model = Conference
#     template_name = 'Conferences/form.html'
#     fields="__all__"
#     success_url = reverse_lazy("conference_list")
# class ConferenceDelete(DeleteView):
#     model = Conference
#     template_name = 'Conferences/conference_confirm_delete.html'
#     success_url = reverse_lazy("liste_conferences")
class ConferenceCreate(LoginRequiredMixin,CreateView):
    model= Conference
    template_name ="conferences/form.html"
    #fields = "__all__"
    form_class =ConferenceForm
    success_url = reverse_lazy("liste_conferences")

class ConferenceUpdate(LoginRequiredMixin,UpdateView):
    model =Conference
    template_name="conferences/form.html"
    #fields="__all__"
    form_class =ConferenceForm
    success_url=reverse_lazy("liste_conferences")

class ConferenceDelete(LoginRequiredMixin,DeleteView):
    model=Conference
    template_name ="conferences/conference_confirm_delete.html"
    success_url =reverse_lazy("liste_conferences")