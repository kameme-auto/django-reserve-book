from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import ReservationForm
from .models import Reservation


class ReservationListView(ListView):
    model = Reservation
    template_name = 'reservation/reservation_list.html'
    context_object_name = 'reservations'


class ReservationCreateView(CreateView):
    model = Reservation
    form_class = ReservationForm
    template_name = 'reservation/reservation_form.html'
    success_url = reverse_lazy('reservation:list')

    def form_valid(self, form):
        messages.success(self.request, '予約を登録しました')
        return super().form_valid(form)


class ReservationDetailView(DetailView):
    model = Reservation
    template_name = 'reservation/reservation_detail.html'


class ReservationUpdateView(UpdateView):
    model = Reservation
    form_class = ReservationForm
    template_name = 'reservation/reservation_form.html'

    def get_success_url(self):
        return reverse_lazy('reservation:detail', kwargs={'pk': self.object.pk})

    def form_valid(self, form):
        messages.success(self.request, '予約を更新しました')
        return super().form_valid(form)


class ReservationDeleteView(DeleteView):
    model = Reservation
    template_name = 'reservation/reservation_confirm_delete.html'
    success_url = reverse_lazy('reservation:list')

    def form_valid(self, form):
        messages.success(self.request, '予約を削除しました')
        return super().form_valid(form)
