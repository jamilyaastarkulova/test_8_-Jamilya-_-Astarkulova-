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

    def __str__(self):
        return f'{self.pk} - {self.title}'
