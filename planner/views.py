import markdown
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import TravelPlan
from .ai_service import generate_travel_plan

def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'home.html')

def features_view(request):
    return render(request, 'features.html')

def about_view(request):
    return render(request, 'about.html')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'auth/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'auth/login.html', {'form': form})

def user_logout(request):
    logout(request)
    return redirect('home')

@login_required
def dashboard(request):
    plans = TravelPlan.objects.filter(user=request.user).order_by('-created_at')
    total_trips = plans.count()
    total_budget = sum(plan.budget for plan in plans)
    context = {
        'recent_plans': plans[:3],
        'total_trips': total_trips,
        'total_budget': total_budget,
    }
    return render(request, 'dashboard.html', context)

@login_required
def profile_view(request):
    from .models import UserProfile
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    total_trips = TravelPlan.objects.filter(user=request.user).count()

    if request.method == 'POST':
        if 'delete_picture' in request.POST:
            if profile.profile_picture:
                profile.profile_picture.delete()
                profile.profile_picture = None
                profile.save()
            messages.success(request, 'Profile picture deleted successfully!')
            return redirect('profile')

        user = request.user
        user.first_name = request.POST.get('first_name', '')
        user.last_name = request.POST.get('last_name', '')
        user.email = request.POST.get('email', '')
        user.save()

        age_val = request.POST.get('age', '').strip()
        profile.age = int(age_val) if age_val.isdigit() else None
        profile.bio = request.POST.get('bio', '')
        if 'profile_picture' in request.FILES:
            profile.profile_picture = request.FILES['profile_picture']
        profile.save()

        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')
    
    return render(request, 'profile.html', {'profile': profile, 'total_trips': total_trips})

@login_required
def planner_form(request):
    if request.method == 'POST':
        destination = request.POST.get('destination')
        budget = request.POST.get('budget')
        days = request.POST.get('days')
        interests = request.POST.get('interests')
        
        # Call AI service
        generated_markdown = generate_travel_plan(destination, budget, days, interests)
        
        # Convert markdown to HTML for saving or displaying
        html_itinerary = markdown.markdown(generated_markdown, extensions=['tables'])
        
        plan = TravelPlan.objects.create(
            user=request.user,
            destination=destination,
            budget=budget,
            days=days,
            interests=interests,
            generated_itinerary=html_itinerary
        )
        return redirect('result', plan_id=plan.id)
        
    return render(request, 'planner/form.html')

@login_required
def result(request, plan_id):
    plan = get_object_or_404(TravelPlan, id=plan_id, user=request.user)
    return render(request, 'planner/result.html', {'plan': plan})

@login_required
def history(request):
    plans = TravelPlan.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'planner/history.html', {'plans': plans})
