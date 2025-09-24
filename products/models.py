from django.db import models
from django_ckeditor_5.fields import CKEditor5Field
from django.utils.text import slugify

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('panels', 'Panels'),
        ('inverters', 'Inverter'),
        ('full_kits', 'Full kits'),
        ('accessories', 'Accessories'),
        ('water_pumps', 'Water pumps'),
        ('solar_lighting', 'Solar lighting'),
        ('solar_batteries', 'Solar batteries'),
        ('solar_water_heaters', 'Solar water heaters'),
    ]

    name = models.CharField(max_length=100)
    slug = models.SlugField( blank=True,null=True, max_length=255)
    image = models.ImageField(upload_to='product_images/')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = CKEditor5Field(config_name='default')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='panels')

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
