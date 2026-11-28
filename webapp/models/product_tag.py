from django.db import models


class ProductTag(models.Model):
    product = models.ForeignKey('webapp.Product', related_name='product_tags', on_delete=models.CASCADE,
                                verbose_name='Статья')
    tag = models.ForeignKey('webapp.Tag', related_name='tag_products', on_delete=models.CASCADE, verbose_name='Тег')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")
