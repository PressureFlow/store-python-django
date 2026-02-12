from django.db import models
from users.models import User
import boto3


class ProductCategory(models.Model):
    name = models.CharField(max_length=128, unique=True)
    description = models.TextField(null=True, blank=True)

    class Meta:
        verbose_name_plural = 'Категории'
        verbose_name = 'Категория'

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=128, unique=True)
    description = models.TextField(null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='products_images', null=True, blank=True)
    image_s3_url = models.URLField(null=True, blank=True)
    category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE)

    class Meta:
        verbose_name_plural = 'Продукты'
        verbose_name = 'Продукт'


    def __str__(self):
        return f'Продукт: {self.name} | Категория: {self.category.name}'

    # def save(self, *args, **kwargs):
    #     super().save(*args, **kwargs)  # сначала сохраняем локально
    #     if self.image:
    #         session = boto3.session.Session()
    #         s3 = session.client(service_name='s3')
    #         bucket_name = 'c03765ff45e5-playful-dale'
    #         self.image.open()
    #         s3.put_object(
    #             Bucket=bucket_name,
    #             Key=f"media/products_images/{self.image.name.split('/')[-1]}",
    #             Body=self.image.read(),
    #             ChecksumSHA256=''
    #         )
    #         self.image.close()

class BasketQuerySet(models.QuerySet):
    def total_sum(self):
        return sum(basket.sum() for basket in self)

    def total_quantity(self):
        return sum(basket.quantity for basket in self)

class Basket(models.Model):
    user = models.ForeignKey(to=User, on_delete=models.CASCADE)
    product = models.ForeignKey(to=Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=0)
    created_timestamp = models.DateTimeField(auto_now_add=True)

    objects = BasketQuerySet.as_manager()

    def __str__(self):
        return f'Корзина для {self.user.email} | Продукт: {self.product.name}'

    def sum(self):
        return self.quantity * self.product.price



