from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from .forms import ReservationForm
from .models import Reservation


class ReservationListView(ListView):
    model = Reservation
    template_name = 'reservation/reservation_list.html'
    context_object_name = 'reservations'

    def get_queryset(self):
        qs = super().get_queryset()
        status = self.request.GET.get('status')
        if status in (Reservation.STATUS_CONFIRMED, Reservation.STATUS_CANCELLED, Reservation.STATUS_VISITED):
            qs = qs.filter(status=status)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['current_status'] = self.request.GET.get('status', '')
        return ctx


class ReservationCreateView(CreateView):
    model = Reservation
    form_class = ReservationForm
    template_name = 'reservation/reservation_form.html'
    success_url = reverse_lazy('reservation:list')

    def get_initial(self):
        initial = super().get_initial()
        date = self.request.GET.get('date')
        if date:
            initial['date'] = date
        return initial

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


class ReservationStatusView(View):
    STATUS_LABELS = {
        Reservation.STATUS_CONFIRMED: '予約確定',
        Reservation.STATUS_CANCELLED: 'キャンセル',
        Reservation.STATUS_VISITED: '来店済み',
    }

    def post(self, request, pk):
        reservation = get_object_or_404(Reservation, pk=pk)
        new_status = request.POST.get('status')
        if new_status in self.STATUS_LABELS:
            reservation.status = new_status
            reservation.save()
            messages.success(request, f'ステータスを「{self.STATUS_LABELS[new_status]}」に変更しました')
        return redirect('reservation:list')


class CalendarView(TemplateView):
    template_name = 'reservation/calendar.html'


class ReservationApiView(ListView):
    model = Reservation

    def get_queryset(self):
        qs = super().get_queryset()
        start = self.request.GET.get('start')
        end = self.request.GET.get('end')
        if start:
            qs = qs.filter(date__gte=start[:10])
        if end:
            qs = qs.filter(date__lte=end[:10])
        return qs

    def render_to_response(self, context, **kwargs):
        STATUS_COLORS = {
            'confirmed': '#0d6efd',
            'cancelled': '#dc3545',
            'visited': '#198754',
        }
        events = []
        for r in self.get_queryset():
            events.append({
                'id': r.pk,
                'title': f'{r.time.strftime("%H:%M")} {r.customer_name}（{r.party_size}名）',
                'start': f'{r.date}T{r.time}',
                'url': reverse('reservation:detail', args=[r.pk]),
                'backgroundColor': STATUS_COLORS.get(r.status, '#6c757d'),
                'borderColor': STATUS_COLORS.get(r.status, '#6c757d'),
            })
        return JsonResponse(events, safe=False)
