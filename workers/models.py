from django.db import models

class Worker(models.Model):
    PAYMENT_CHOICES = [
        ('per_piece', 'Per Piece'),
        ('per_feet', 'Per Feet'),
        ('monthly', 'Monthly'),
    ]

    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    address = models.TextField(blank=True)
    skill_type = models.CharField(max_length=100, blank=True)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES, default='monthly')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']
