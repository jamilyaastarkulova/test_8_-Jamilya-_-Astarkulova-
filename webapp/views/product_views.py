from urllib.parse import urlencode

from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.db.models import Avg, Q
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from webapp.forms import ProductForm, SimpleSearchForm
from webapp.models import Product


class IndexView(ListView):
    template_name = 'product/index.html'
    context_object_name = 'products'
    model = Product
    ordering = ['-id']
    paginate_by = 3
    paginate_orphans = 3

    def get_search_form(self):
        return SimpleSearchForm(self.request.GET)

    def get_search_value(self):
        if self.form.is_valid():
            return self.form.cleaned_data['search']
        return None

    def get(self, request, *args, **kwargs):
        self.form = self.get_search_form()
        self.search_value = self.get_search_value()
        return super().get(request, *args, **kwargs)

    def get_context_data(self, *args, **kwargs):
        context = super().get_context_data(*args, **kwargs)
        context['form'] = self.form
        if self.search_value:
            context['query'] = urlencode({'search': self.search_value})
            context['search'] = self.search_value

        for product in context['products']:
            avg = product.reviews.filter(is_moderated=True).aggregate(avg=Avg('mark'))['avg']
            product.avg_rating = round(avg, 1) if avg is not None else 0

        return context

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.search_value:
            query = (Q(title__icontains=self.search_value) |
                     Q(content__icontains=self.search_value) |
                     Q(author__icontains=self.search_value))
            queryset = queryset.filter(query)
        return queryset

class ProductView(DetailView):
    template_name = 'product/view.html'
    model = Product

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.has_perm('webapp.change_review'):
            context['reviews'] = self.object.reviews.order_by('-created_at')
        else:
            context['reviews'] = self.object.reviews.filter(is_moderated=True).order_by('-created_at')
        avg = self.object.reviews.filter(is_moderated=True).aggregate(avg=Avg('mark'))['avg']
        context['avg_rating'] = round(avg, 1) if avg is not None else 0
        return context


class ProductCreateView(LoginRequiredMixin, CreateView):
    template_name = 'product/create.html'
    model = Product
    form_class = ProductForm

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('webapp:product_view', kwargs={'pk': self.object.pk})


class ProductUpdateView(PermissionRequiredMixin, UpdateView):
    template_name = 'product/update.html'
    model = Product
    form_class = ProductForm
    permission_required = 'webapp.change_product'

    def has_permission(self):
        return super().has_permission() or self.get_object().author == self.request.user

    def get_success_url(self):
        return reverse('webapp:product_view', kwargs={'pk': self.object.pk})


class ProductDeleteView(PermissionRequiredMixin, DeleteView):
    template_name = 'product/delete.html'
    model = Product
    success_url = reverse_lazy('webapp:product_list')
    permission_required = 'webapp.delete_product'
