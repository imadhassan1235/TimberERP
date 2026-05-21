"""
Seller Models
=============
Models define the database structure.
Each class = one database table.
Each attribute = one column in the table.
"""

from django.db import models


class Seller(models.Model):
    """
    Seller Table
    ------------
    Stores information about wood suppliers/sellers.
    """
    name = models.CharField(max_length=200, verbose_name="Seller Name")
    phone = models.CharField(max_length=20, verbose_name="Phone Number")
    address = models.TextField(blank=True, verbose_name="Address")
    cnic = models.CharField(max_length=20, blank=True, verbose_name="CNIC")
    company_name = models.CharField(max_length=200, blank=True, verbose_name="Company Name")

    # Auto timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name  # Shows seller name in admin and dropdowns

    class Meta:
        ordering = ['name']  # Sort alphabetically by name
        verbose_name = "Seller"
        verbose_name_plural = "Sellers"
