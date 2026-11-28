from django.contrib.auth import get_user_model
from django.db import models


class Review(models.Model):
    MARK_CHOICES = [
        ('1', 1),
        ('2', 2),
        ('3', 3),
        ('4', 4),
        ('5', 5),
    ]
    is_moderated = models.BooleanField(default=False, null=False, blank=False, verbose_name="Промодерирован")
    product = models.ForeignKey('webapp.Product', related_name='reviews', on_delete=models.CASCADE,
                                verbose_name='Продукт')
    mark = models.CharField(choices=MARK_CHOICES, null=True, blank=True, verbose_name='Оценка')
    text = models.TextField(max_length=600, null=True, blank=True, verbose_name='Комментарий')
    author = models.ForeignKey(get_user_model(), related_name='reviews', on_delete=models.CASCADE,verbose_name='Автор')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

    def __str__(self):
        return f'{self.pk} - {self.text[:20]}'
