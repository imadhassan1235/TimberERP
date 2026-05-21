from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from sellers.models import Seller
from buyers.models import Buyer
from workers.models import Worker
from .models import SellerKhata, BuyerKhata, WorkerKhata
from .forms import SellerKhataForm, BuyerKhataForm, WorkerKhataForm


@login_required
def khata_home(request):
    """Main Khata page showing balance summaries."""
    # Seller balances
    seller_summary = []
    for seller in Seller.objects.all():
        entries = SellerKhata.objects.filter(seller=seller)
        given = sum(e.amount for e in entries.filter(transaction_type='given'))
        received = sum(e.amount for e in entries.filter(transaction_type='received'))
        balance = given - received
        seller_summary.append({'seller': seller, 'given': given, 'received': received, 'balance': balance})

    # Buyer balances
    buyer_summary = []
    for buyer in Buyer.objects.all():
        entries = BuyerKhata.objects.filter(buyer=buyer)
        given = sum(e.amount for e in entries.filter(transaction_type='given'))
        received = sum(e.amount for e in entries.filter(transaction_type='received'))
        balance = given - received
        buyer_summary.append({'buyer': buyer, 'given': given, 'received': received, 'balance': balance})

    # Worker balances
    worker_summary = []
    for worker in Worker.objects.all():
        entries = WorkerKhata.objects.filter(worker=worker)
        paid = sum(e.amount for e in entries)
        worker_summary.append({'worker': worker, 'total_paid': paid})

    return render(request, 'khata/khata_home.html', {
        'seller_summary': seller_summary,
        'buyer_summary': buyer_summary,
        'worker_summary': worker_summary,
    })


@login_required
def seller_khata_add(request):
    if request.method == 'POST':
        form = SellerKhataForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Seller ledger entry added!')
            return redirect('khata_home')
    else:
        form = SellerKhataForm()
    return render(request, 'khata/khata_form.html', {'form': form, 'title': 'Add Seller Khata Entry'})


@login_required
def buyer_khata_add(request):
    if request.method == 'POST':
        form = BuyerKhataForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Buyer ledger entry added!')
            return redirect('khata_home')
    else:
        form = BuyerKhataForm()
    return render(request, 'khata/khata_form.html', {'form': form, 'title': 'Add Buyer Khata Entry'})


@login_required
def worker_khata_add(request):
    if request.method == 'POST':
        form = WorkerKhataForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Worker ledger entry added!')
            return redirect('khata_home')
    else:
        form = WorkerKhataForm()
    return render(request, 'khata/khata_form.html', {'form': form, 'title': 'Add Worker Khata Entry'})
