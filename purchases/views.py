from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Purchase
from .forms import PurchaseForm

@login_required
def purchase_list(request):
    purchases = Purchase.objects.select_related('seller').order_by('-date')
    total = sum(p.total_amount for p in purchases)
    return render(request, 'purchases/purchase_list.html', {'purchases': purchases, 'total': total})

@login_required
def purchase_add(request):
    if request.method == 'POST':
        form = PurchaseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Purchase entry added!')
            return redirect('purchase_list')
    else:
        form = PurchaseForm()
    return render(request, 'purchases/purchase_form.html', {'form': form, 'title': 'Add Purchase'})

@login_required
def purchase_edit(request, pk):
    purchase = get_object_or_404(Purchase, pk=pk)
    if request.method == 'POST':
        form = PurchaseForm(request.POST, instance=purchase)
        if form.is_valid():
            form.save()
            messages.success(request, 'Purchase updated!')
            return redirect('purchase_list')
    else:
        form = PurchaseForm(instance=purchase)
    return render(request, 'purchases/purchase_form.html', {'form': form, 'title': 'Edit Purchase'})

@login_required
def purchase_delete(request, pk):
    purchase = get_object_or_404(Purchase, pk=pk)
    if request.method == 'POST':
        purchase.delete()
        messages.success(request, 'Purchase deleted!')
        return redirect('purchase_list')
    return render(request, 'purchases/purchase_confirm_delete.html', {'purchase': purchase})
