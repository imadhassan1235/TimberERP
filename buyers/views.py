from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Buyer
from .forms import BuyerForm

@login_required
def buyer_list(request):
    search_query = request.GET.get('search', '')
    buyers = Buyer.objects.all()
    if search_query:
        buyers = buyers.filter(name__icontains=search_query)
    return render(request, 'buyers/buyer_list.html', {'buyers': buyers, 'search_query': search_query})

@login_required
def buyer_add(request):
    if request.method == 'POST':
        form = BuyerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Buyer added successfully!')
            return redirect('buyer_list')
    else:
        form = BuyerForm()
    return render(request, 'buyers/buyer_form.html', {'form': form, 'title': 'Add Buyer'})

@login_required
def buyer_edit(request, pk):
    buyer = get_object_or_404(Buyer, pk=pk)
    if request.method == 'POST':
        form = BuyerForm(request.POST, instance=buyer)
        if form.is_valid():
            form.save()
            messages.success(request, 'Buyer updated successfully!')
            return redirect('buyer_list')
    else:
        form = BuyerForm(instance=buyer)
    return render(request, 'buyers/buyer_form.html', {'form': form, 'title': 'Edit Buyer', 'buyer': buyer})

@login_required
def buyer_delete(request, pk):
    buyer = get_object_or_404(Buyer, pk=pk)
    if request.method == 'POST':
        buyer.delete()
        messages.success(request, 'Buyer deleted!')
        return redirect('buyer_list')
    return render(request, 'buyers/buyer_confirm_delete.html', {'buyer': buyer})

@login_required
def buyer_detail(request, pk):
    buyer = get_object_or_404(Buyer, pk=pk)
    sales = buyer.sale_set.order_by('-date')
    return render(request, 'buyers/buyer_detail.html', {'buyer': buyer, 'sales': sales})
