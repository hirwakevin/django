from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Member


# ── Authentication ────────────────────────────────────────────────────────────

def login_view(request):
    """Login page – redirects to index on success."""
    if request.user.is_authenticated:
        return redirect('index')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            next_url = request.POST.get('next') or request.GET.get('next') or 'index'
            return redirect(next_url)
        else:
            # Re-render form with error flag so the template shows the alert
            from django import forms as django_forms
            class _FakeForm:
                errors = True
            return render(request, 'login.html', {'form': _FakeForm()})

    return render(request, 'login.html', {})


def logout_view(request):
    """Log out and send user back to login page."""
    logout(request)
    return redirect('login')


# ── Member CRUD ───────────────────────────────────────────────────────────────

@login_required(login_url='login')
def index(request):
    mem = Member.objects.all()
    return render(request, 'index.html', {'mem': mem})


@login_required(login_url='login')
def add(request):
    return render(request, 'add.html')


@login_required(login_url='login')
def addrec(request):
    x = request.POST['first']
    y = request.POST['last']
    z = request.POST['country']
    mem = Member(firstname=x, lastname=y, country=z)
    mem.save()
    return redirect('index')


@login_required(login_url='login')
def delete(request, id):
    mem = Member.objects.get(id=id)
    mem.delete()
    return redirect('index')


@login_required(login_url='login')
def update(request, id):
    mem = Member.objects.get(id=id)
    return render(request, 'update.html', {'mem': mem})


@login_required(login_url='login')
def uprec(request, id):
    x = request.POST['first']
    y = request.POST['last']
    z = request.POST['country']
    mem = Member.objects.get(id=id)
    mem.firstname = x
    mem.lastname = y
    mem.country = z
    mem.save()
    return redirect('index')
