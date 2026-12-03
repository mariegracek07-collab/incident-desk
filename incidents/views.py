from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, FormView, ListView, TemplateView
from .forms import IncidentForm
from .models import Incident

class HomeView(TemplateView):
    template_name = "home.html"

class RegisterView(FormView):
    template_name = "registration/register.html"
    form_class = UserCreationForm
    success_url = reverse_lazy("incidents:list")

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        messages.success(self.request, "Votre compte est prêt. Vous pouvez créer votre premier signalement.")
        return super().form_valid(form)

class OwnedIncidentsMixin(LoginRequiredMixin):
    def get_queryset(self):
        if self.request.user.has_perm("incidents.delete_any_incident"):
            return Incident.objects.all()
        # Keep both list and detail views scoped to the signed-in reporter.
        return Incident.objects.filter(created_by=self.request.user)

class IncidentListView(OwnedIncidentsMixin, ListView):
    model = Incident
    template_name = "incidents/list.html"
    context_object_name = "incidents"
    paginate_by = 10

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_incident_admin"] = self.request.user.has_perm("incidents.delete_any_incident")
        return context

class IncidentDetailView(OwnedIncidentsMixin, DetailView):
    model = Incident
    template_name = "incidents/detail.html"
    context_object_name = "incident"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_incident_admin"] = self.request.user.has_perm("incidents.delete_any_incident")
        return context

class IncidentDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Incident
    permission_required = "incidents.delete_any_incident"
    template_name = "incidents/confirm_delete.html"
    success_url = reverse_lazy("incidents:list")

class IncidentCreateView(LoginRequiredMixin, CreateView):
    model = Incident
    form_class = IncidentForm
    template_name = "incidents/form.html"

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        response = super().form_valid(form)
        messages.success(self.request, "Your incident has been recorded.")
        return response

    def get_success_url(self):
        return reverse("incidents:detail", kwargs={"pk": self.object.pk})
