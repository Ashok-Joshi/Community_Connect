from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User  # Add this import
from .models import Project, Volunteer
from .forms import VolunteerRegistrationForm


def home(request):
    projects = Project.objects.filter(
        is_active=True).order_by('-created_at')[:6]
    return render(request, 'core/home.html', {'projects': projects})


def project_list(request):
    projects = Project.objects.filter(is_active=True).order_by('-created_at')
    return render(request, 'core/project_list.html', {'projects': projects})


def project_detail(request, project_id):
    project = Project.objects.get(id=project_id)

    # Debug print to console
    print(
        f"PROJECT DETAIL VIEW - Time Commitment: '{project.time_commitment}'")
    print(f"PROJECT DETAIL VIEW - Type: {type(project.time_commitment)}")

    return render(request, 'core/project_detail.html', {'project': project})


def volunteer_signup(request):
    if request.method == 'POST':
        user_form = UserCreationForm(request.POST)
        volunteer_form = VolunteerRegistrationForm(request.POST)

        if user_form.is_valid() and volunteer_form.is_valid():
            # Create user
            user = user_form.save()

            # Create volunteer profile
            volunteer = volunteer_form.save(commit=False)
            volunteer.user = user
            volunteer.save()

            # Log the user in
            login(request, user)
            messages.success(
                request, 'Account created successfully! Welcome to Community Connect!')
            return redirect('core:home')
    else:
        user_form = UserCreationForm()
        volunteer_form = VolunteerRegistrationForm()

    return render(request, 'core/signup.html', {
        'user_form': user_form,
        'volunteer_form': volunteer_form
    })


def volunteer_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                return redirect('core:home')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()

    return render(request, 'core/login.html', {'form': form})


def volunteer_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('core:home')


@login_required
def dashboard(request):
    try:
        volunteer = Volunteer.objects.get(user=request.user)
        applications = volunteer.projectapplication_set.all()
    except Volunteer.DoesNotExist:
        volunteer = None
        applications = []

    return render(request, 'core/dashboard.html', {
        'volunteer': volunteer,
        'applications': applications
    })


def reset_password(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        new_password1 = request.POST.get('new_password1')
        new_password2 = request.POST.get('new_password2')

        try:
            user = User.objects.get(username=username)

            # Check if passwords match
            if new_password1 != new_password2:
                messages.error(request, 'New passwords do not match.')
                return render(request, 'core/reset_password.html')

            # Validate password using Django's built-in validation
            try:
                # Validate the password
                from django.contrib.auth.password_validation import validate_password
                validate_password(new_password1, user)
            except Exception as e:
                messages.error(
                    request, f'Password validation failed: {", ".join(e.messages)}')
                return render(request, 'core/reset_password.html')

            # If validation passes, set the new password
            user.set_password(new_password1)
            user.save()
            messages.success(
                request, f'Password has been reset successfully for {username}! You can now login with your new password.')
            return redirect('core:login')

        except User.DoesNotExist:
            messages.error(request, 'User with this username does not exist.')

    return render(request, 'core/reset_password.html')
