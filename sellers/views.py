"""
Seller Views
============
Function-based views for Seller CRUD operations.
CRUD = Create, Read, Update, Delete
"""

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Seller
from .forms import SellerForm


@login_required
def seller_list(request):
    """Show all sellers with optional search."""
    search_query = request.GET.get('search', '')
    sellers = Seller.objects.all()

    if search_query:
        sellers = sellers.filter(name__icontains=search_query)  # Case-insensitive search

    return render(request, 'sellers/seller_list.html', {
        'sellers': sellers,
        'search_query': search_query
    })


@login_required
def seller_add(request):
    """Add a new seller."""
    if request.method == 'POST':
        form = SellerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Seller added successfully!')
            return redirect('seller_list')
    else:
        form = SellerForm()
    return render(request, 'sellers/seller_form.html', {'form': form, 'title': 'Add Seller'})


@login_required
def seller_edit(request, pk):
    """Edit an existing seller."""
    seller = get_object_or_404(Seller, pk=pk)  # Get seller or show 404 error
    if request.method == 'POST':
        form = SellerForm(request.POST, instance=seller)
        if form.is_valid():
            form.save()
            messages.success(request, 'Seller updated successfully!')
            return redirect('seller_list')
    else:
        form = SellerForm(instance=seller)
    return render(request, 'sellers/seller_form.html', {'form': form, 'title': 'Edit Seller', 'seller': seller})


@login_required
def seller_delete(request, pk):
    """Delete a seller."""
    seller = get_object_or_404(Seller, pk=pk)
    if request.method == 'POST':
        seller.delete()
        messages.success(request, 'Seller deleted successfully!')
        return redirect('seller_list')
    return render(request, 'sellers/seller_confirm_delete.html', {'seller': seller})


@login_required
def seller_detail(request, pk):
    """View seller details and their purchase history."""
    seller = get_object_or_404(Seller, pk=pk)
    purchases = seller.purchase_set.order_by('-date')  # Related purchases
    return render(request, 'sellers/seller_detail.html', {'seller': seller, 'purchases': purchases})
