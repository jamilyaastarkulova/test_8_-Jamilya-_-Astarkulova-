from django.shortcuts import get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse
from django.views.generic import CreateView, UpdateView, DeleteView

from webapp.forms import ReviewForm
from webapp.models import Product, Review


class ReviewCreateView(LoginRequiredMixin, CreateView):
    template_name = 'review/create.html'
    model = Review
    form_class = ReviewForm

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def form_valid(self, form):
        if not self.request.user.has_perm('webapp.change_review'):
            form.instance.is_moderated = False
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('webapp:product_view', kwargs={'pk': self.object.product.pk})

class ReviewUpdateView(PermissionRequiredMixin, UpdateView):
    template_name = 'review/update.html'
    model = Review
    form_class = ReviewForm
    permission_required = 'webapp.change_review'

    def get_success_url(self):
        return reverse('webapp:product_view', kwargs={'pk': self.object.product.pk})


class ReviewDeleteView(PermissionRequiredMixin, DeleteView):
    template_name = 'review/delete.html'
    model = Review
    permission_required = 'webapp.delete_review'

    def get_success_url(self):
        return reverse('webapp:product_view', kwargs={'pk': self.object.product.pk})
