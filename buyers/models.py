from django.db import models

class Buyer(models.Model):
    name = models.CharField(max_length=200, verbose_name="Buyer Name")
    phone = models.CharField(max_length=20, verbose_name="Phone Number")
    address = models.TextField(blank=True, verbose_name="Address")
    shop_company_name = models.CharField(max_length=200, blank=True, verbose_name="Shop/Company Name")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']
