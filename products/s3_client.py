# products/s3_client.py
from django.db.models.signals import post_save
from django.dispatch import receiver
import boto3

from products.models import Product


@receiver(post_save, sender=Product)
def upload_to_s3(sender, instance, created, **kwargs):
    if not instance.image:
        return

    session = boto3.session.Session()
    s3 = session.client(service_name='s3')

    bucket_name = 'c03765ff45e5-playful-dale'
    filename = instance.image.name.split('/')[-1]
    s3_key = f"media/products_images/{filename}"

    instance.image.open()
    file_data = instance.image.read()
    instance.image.close()

    s3.put_object(
        Bucket=bucket_name,
        Key=s3_key,
        Body=file_data,
        ContentType='image/jpeg',  # важно для браузера
        ACL='public-read'
    )

    s3_url = f"https://s3.ru1.storage.beget.cloud/{bucket_name}/{s3_key}"

    # обновляем без повторного сигнала
    Product.objects.filter(pk=instance.pk).update(image_s3_url=s3_url)
