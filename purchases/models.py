"""
Purchase Model
==============
Records every wood purchase from sellers.
Has ForeignKey to Seller - meaning each purchase belongs to one seller.
"""

from django.db import models
from sellers.models import Seller


class Purchase(models.Model):
    PAYMENT_CHOICES = [
        ('cash', 'Cash'),
        ('cheque', 'Cheque'),
        ('credit', 'Credit'),
    ]

    date = models.DateField()
    seller = models.ForeignKey(Seller, on_delete=models.PROTECT)  # Don't delete seller if they have purchases
    wood_type = models.CharField(max_length=100)
    bundle_count = models.IntegerField(default=0)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    size = models.CharField(max_length=100, blank=True)
    rate = models.DecimalField(max_digits=10, decimal_places=2)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    payment_method = models.CharField(max_length=10, choices=PAYMENT_CHOICES, default='cash')
    cheque_number = models.CharField(max_length=50, blank=True)
    remaining_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.wood_type} from {self.seller.name} on {self.date}"

    class Meta:
        ordering = ['-date']
