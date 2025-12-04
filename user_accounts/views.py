from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .decorators import role_required
from .forms import UserRegisterForm, LoginForm
from .models import CustomUser


def home(request):
    return render(request, 'accounts/home.html')


def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully. You can login now.')
            return redirect('login')
    else:
        form = UserRegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = LoginForm(request=request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    total_users = CustomUser.objects.count()
    total_admins = CustomUser.objects.filter(role='admin').count()
    total_managers = CustomUser.objects.filter(role='manager').count()
    total_normal_users = CustomUser.objects.filter(role='user').count()

    if request.user.role in ['admin', 'manager']:
        users = CustomUser.objects.all().order_by('-date_joined')[:5]
    else:
        users = CustomUser.objects.filter(id=request.user.id)

    context = {
        'users': users,
        'total_users': total_users,
        'total_admins': total_admins,
        'total_managers': total_managers,
        'total_normal_users': total_normal_users,
    }
    return render(request, 'accounts/dashboard.html', context)


@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html')


@login_required
def edit_profile(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')

        request.user.email = email
        request.user.first_name = first_name
        request.user.last_name = last_name
        request.user.save()

        messages.success(request, 'Profile updated successfully.')
        return redirect('profile')

    return render(request, 'accounts/edit_profile.html')


@login_required
@role_required(['admin'])
def user_list(request):
    q = request.GET.get('q', '').strip()
    users = CustomUser.objects.all().order_by('-date_joined')

    if q:
        users = users.filter(
            Q(username__icontains=q) |
            Q(email__icontains=q) |
            Q(role__icontains=q)
        )

    context = {
        'users': users,
        'q': q,
    }
    return render(request, 'accounts/user_list.html', context)


@login_required
@role_required(['admin'])
def user_create(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'User created successfully.')
            return redirect('user_list')
    else:
        form = UserRegisterForm()
    return render(request, 'accounts/user_form.html', {'form': form, 'title': 'Create User'})


@login_required
@role_required(['admin'])
def user_edit(request, user_id):
    user = get_object_or_404(CustomUser, pk=user_id)
    if request.method == 'POST':
        role = request.POST.get('role')
        is_active = request.POST.get('is_active') == 'on'
        user.role = role
        user.is_active = is_active
        user.save()
        messages.success(request, 'User updated successfully.')
        return redirect('user_list')

    return render(request, 'accounts/user_edit.html', {'user_obj': user})


@login_required
@role_required(['admin'])
def user_delete(request, user_id):
    user = get_object_or_404(CustomUser, pk=user_id)
    if request.method == 'POST':
        user.delete()
        messages.success(request, 'User deleted successfully.')
        return redirect('user_list')
    return render(request, 'accounts/user_delete_confirm.html', {'user_obj': user})


def about(request):
    return render(request, 'accounts/about_us.html')


def contact(request):
    return render(request, 'accounts/contact_us.html')


def help_page(request):
    return render(request, 'accounts/help.html')


def privacy_policy(request):
    return render(request, 'accounts/privacy_policy.html')


def terms_of_service(request):
    return render(request, 'accounts/terms_of_service.html')
