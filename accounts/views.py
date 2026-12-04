<<<<<<< HEAD
from .forms import InternshipRequestForm, StudentRegistrationForm
from .models import InternshipRequest
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.models import Group
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.http import HttpResponseBadRequest
from django.views.decorators.http import require_POST


# User Login
def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        form.fields["username"].widget.attrs.pop("autofocus", None)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(
                request, f"Welcome back, {user.username}!"
            )
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password.")

    else:
        form = AuthenticationForm()
        form.fields["username"].widget.attrs.pop("autofocus", None)

    return render(request, 'accounts/login.html', {'form': form})


# User Logout
def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')


@login_required
def dashboard(request):
    user = request.user
    roles = set(user.groups.values_list("name", flat=True))
    context = {
        "is_student": "Student" in roles,
        "is_lecturer": "Lecturer" in roles or user.is_superuser,
        "is_admin": "Admin" in roles or user.is_superuser,
    }
    if context["is_student"]:
        context["my_requests"] = user.internship_requests.all()

    return render(request, "accounts/dashboard.html", context)


def reviewable_requests(user):
    requests = InternshipRequest.objects.select_related("student")
    roles = set(user.groups.values_list("name", flat=True))
    if user.is_superuser or "Admin" in roles:
        return requests
    if "Lecturer" not in roles:
        raise PermissionDenied
    return requests


@login_required
def lecturer_dashboard(request):
    return render(
        request,
        "accounts/lecturer_dashboard.html",
        {"internship_requests": reviewable_requests(request.user)},
    )


@login_required
def create_internship_request(request):
    if not request.user.groups.filter(name="Student").exists():
        raise PermissionDenied

    if request.method == "POST":
        form = InternshipRequestForm(request.POST)
        if form.is_valid():
            internship_request = form.save(commit=False)
            internship_request.student = request.user
            internship_request.save()
            messages.success(request, "Internship request submitted.")
            return redirect("dashboard")
    else:
        form = InternshipRequestForm()

    return render(request, "accounts/request_form.html", {"form": form})


@login_required
@require_POST
def review_internship_request(request, pk):
    internship_request = get_object_or_404(reviewable_requests(request.user), pk=pk)
    decision = request.POST.get("status")
    if decision not in (InternshipRequest.Status.APPROVED, InternshipRequest.Status.REJECTED):
        return HttpResponseBadRequest("Choose Approve or Reject.")

    updated = InternshipRequest.objects.filter(
        pk=internship_request.pk, status=InternshipRequest.Status.PENDING,
    ).update(status=decision)
    if updated:
        messages.success(request, "Internship request updated.")
    else:
        messages.info(request, "This request has already been reviewed.")
    return redirect("lecturer_dashboard")


# Challenge A - Profile Page
@login_required
def profile(request):

    user = request.user

    groups = user.groups.all()

    role = (
        groups.first().name
        if groups.exists()
        else "No role assigned"
    )

    return render(
        request,
        'accounts/profile.html',
        {
            'user': user,
            'role': role,
        }
    )

def register(request):

    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            with transaction.atomic():
                student = form.save()
                student_group, _ = Group.objects.get_or_create(name="Student")
                student.groups.add(student_group)
            messages.success(
                request,
                'Registration successful! Please log in.'
            )
            return redirect('login')

    else:
        form = StudentRegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
=======
from .forms import StudentRegistrationForm
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import PermissionDenied


# User Login
def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(
                request, f"Welcome back, {user.username}!"
            )
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password.")

    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


# User Logout
def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')


# Student Dashboard
@login_required
def dashboard(request):
    return render(
        request,
        'accounts/dashboard.html',
        {'user': request.user}
    )


# Lecturer Dashboard (403 Forbidden Protection)
@login_required
def lecturer_dashboard(request):

    if not (
        request.user.groups.filter(name='Lecturer').exists()
        or request.user.is_superuser
    ):
        raise PermissionDenied

    return render(
        request,
        'accounts/lecturer_dashboard.html'
    )


# Challenge A - Profile Page
@login_required
def profile(request):

    user = request.user

    groups = user.groups.all()

    role = (
        groups.first().name
        if groups.exists()
        else "No role assigned"
    )

    return render(
        request,
        'accounts/profile.html',
        {
            'user': user,
            'role': role,
        }
    )

def register(request):

    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Registration successful! Please log in.'
            )
            return redirect('login')

    else:
        form = StudentRegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
>>>>>>> bc9402e45a7dcafe88edafd1810052362360dbbe
    )