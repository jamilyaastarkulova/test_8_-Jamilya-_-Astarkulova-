from collections import defaultdict

from django.contrib.auth import get_user_model
from django.db import models
from webapp.validators import MinLengthValidator


class Product(models.Model):
    CATEGORY_CHOICES = [
        ('clothes', 'Одежда'),
        ('products', 'Продукты'),
        ('toys', 'Игрушки'),
    ]
    title = models.CharField(max_length=50, null=False, blank=False, verbose_name="Название")
    content = models.TextField(max_length=5000, validators=[MinLengthValidator(20)], null=True, blank=True,
                               verbose_name="Описание")
    picture = models.ImageField(null=True, blank=True, upload_to='product_pics', verbose_name='Картинка')
    category = models.CharField(choices=CATEGORY_CHOICES, default='clothes', null=False, blank=False, verbose_name='Категория')


    #status = models.ForeignKey('webapp.Status', related_name='products', null=True, on_delete=models.CASCADE, verbose_name='Статус')
    #author = models.ForeignKey(get_user_model(), related_name='products', on_delete=models.CASCADE, verbose_name='Автор')
    #created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    #updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")
    #tags = models.ManyToManyField('webapp.Tag', related_name='products', through='webapp.ProductTag', through_fields=('product', 'tag'), blank=True, verbose_name='Теги')

    def __str__(self):
        return f'{self.pk} - {self.title}'
