from django.db import models
from buyers.models import Buyer

class Sale(models.Model):
    PAYMENT_CHOICES = [
        ('cash', 'Cash'),
        ('credit', 'Credit'),
        ('cheque', 'Cheque'),
    ]

    date = models.DateField()
    buyer = models.ForeignKey(Buyer, on_delete=models.PROTECT)
    product_name = models.CharField(max_length=200)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    size = models.CharField(max_length=100, blank=True)
    rate = models.DecimalField(max_digits=10, decimal_places=2)
    transport_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_bill = models.DecimalField(max_digits=12, decimal_places=2)
    payment_method = models.CharField(max_length=10, choices=PAYMENT_CHOICES, default='cash')
    cheque_number = models.CharField(max_length=50, blank=True)
    remaining_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product_name} to {self.buyer.name} on {self.date}"

    class Meta:
        ordering = ['-date']
