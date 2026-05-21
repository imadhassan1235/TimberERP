from django.db import models

class Expense(models.Model):
    CATEGORY_CHOICES = [
        ('worker', 'Worker Expense'),
        ('fuel', 'Fuel'),
        ('tea', 'Tea'),
        ('transport', 'Transport'),
        ('rent', 'Rent'),
        ('electricity', 'Electricity'),
        ('other', 'Other'),
    ]

    title = models.CharField(max_length=200, verbose_name="Expense Title")
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - Rs.{self.amount}"

    class Meta:
        ordering = ['-date']
