"""
Khata (Ledger) Models
=====================
Tracks financial transactions with sellers, buyers, and workers.
"""

from django.db import models
from sellers.models import Seller
from buyers.models import Buyer
from workers.models import Worker


class SellerKhata(models.Model):
    """Ledger entries for seller payments."""
    TRANSACTION_CHOICES = [
        ('given', 'Amount Given'),      # Money paid to seller
        ('received', 'Amount Received'), # Credit/goods received back
    ]

    seller = models.ForeignKey(Seller, on_delete=models.CASCADE)
    date = models.DateField()
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_CHOICES)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.seller.name} - {self.transaction_type} - Rs.{self.amount}"

    class Meta:
        ordering = ['-date']


class BuyerKhata(models.Model):
    """Ledger entries for buyer payments."""
    TRANSACTION_CHOICES = [
        ('given', 'Amount Given (Credit)'),
        ('received', 'Amount Received'),
    ]

    buyer = models.ForeignKey(Buyer, on_delete=models.CASCADE)
    date = models.DateField()
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_CHOICES)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.buyer.name} - {self.transaction_type} - Rs.{self.amount}"

    class Meta:
        ordering = ['-date']


class WorkerKhata(models.Model):
    """Ledger entries for worker payments."""
    TRANSACTION_CHOICES = [
        ('paid', 'Salary Paid'),
        ('advance', 'Advance Given'),
    ]

    worker = models.ForeignKey(Worker, on_delete=models.CASCADE)
    date = models.DateField()
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_CHOICES)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.worker.name} - {self.transaction_type} - Rs.{self.amount}"

    class Meta:
        ordering = ['-date']
