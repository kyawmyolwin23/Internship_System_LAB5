from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from django.contrib import messages
from django.core.exceptions import PermissionDenied

from .models import CustomUser, InternshipRequest
from .forms import CustomUserCreationForm, InternshipRequestForm


def _get_user_role(user):
    if user.is_superuser or user.groups.filter(name='Admin').exists():
        return 'Admin'
    if user.groups.filter(name='Lecturer').exists():
        return 'Lecturer'
    if user.groups.filter(name='Student').exists():
        return 'Student'
    return 'Unassigned'


def user_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')


def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            student_group, _ = Group.objects.get_or_create(name='Student')
            user.groups.add(student_group)
            messages.success(request, "Account created successfully! Please log in.")
            return redirect('login')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def profile(request):
    role = _get_user_role(request.user)
    groups = list(request.user.groups.values_list('name', flat=True))
    return render(request, 'accounts/profile.html', {
        'user': request.user,
        'role': role,
        'groups': groups,
    })


@login_required
def dashboard(request):
    role = _get_user_role(request.user)
    context = {
        'user': request.user,
        'role': role,
    }

    if role == 'Student':
        context['my_requests'] = InternshipRequest.objects.filter(student=request.user).order_by('-created_at')
        context['request_form'] = InternshipRequestForm()
    elif role == 'Lecturer':
        context['review_queue'] = InternshipRequest.objects.all().order_by('-created_at')
    elif role == 'Admin':
        context['all_users'] = CustomUser.objects.all().order_by('id')
        context['all_requests'] = InternshipRequest.objects.all().order_by('-created_at')

    return render(request, 'accounts/dashboard.html', context)


@login_required
def lecturer_dashboard(request):
    if not (request.user.groups.filter(name='Lecturer').exists() or request.user.is_superuser):
        raise PermissionDenied
    review_queue = InternshipRequest.objects.all().order_by('-created_at')
    return render(request, 'accounts/lecturer_dashboard.html', {
        'review_queue': review_queue,
        'role': _get_user_role(request.user),
    })


@login_required
def create_internship_request(request):
    role = _get_user_role(request.user)
    if role not in ('Student', 'Admin'):
        raise PermissionDenied

    if request.method == 'POST':
        form = InternshipRequestForm(request.POST)
        if form.is_valid():
            internship_req = form.save(commit=False)
            internship_req.student = request.user
            internship_req.save()
            messages.success(request, "Internship request submitted successfully.")
        else:
            messages.error(request, "Failed to submit internship request.")
    return redirect('dashboard')


@login_required
def update_request_status(request, request_id, new_status):
    if not (
        request.user.groups.filter(name__in=['Lecturer', 'Admin']).exists()
        or request.user.is_superuser
    ):
        raise PermissionDenied

    if new_status not in ('Approved', 'Rejected', 'Pending'):
        messages.error(request, "Invalid status.")
        return redirect('dashboard')

    if request.method == 'POST':
        internship_req = get_object_or_404(InternshipRequest, id=request_id)
        internship_req.status = new_status
        internship_req.save()
        messages.success(request, f"Request #{internship_req.id} marked as {new_status}.")

    next_url = request.POST.get('next', 'dashboard')
    return redirect(next_url)
