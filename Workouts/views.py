from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from django.core.exceptions import ObjectDoesNotExist
from .forms import ProfileForm 
from .forms import WorkoutForm  
from .models import Workout, Profile

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            
            # 🛡️ Try to safely access the profile
            try:
                profile = user.profile  # this will raise error if profile doesn't exist
                return redirect('dashboard')  # 🚀 Profile exists
            except ObjectDoesNotExist:
                return redirect('create_profile')  # ⛑️ No profile yet, go create it

        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')


def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            return render(request, 'register.html', {'error': 'Passwords do not match'})

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})

        user = User.objects.create_user(username=username, password=password)
        user.save()

        # ✅ Login and redirect to profile creation
        login(request, user)
        return redirect('create_profile')

    return render(request, 'register.html')



def home_view(request):
    return render(request, 'home.html')

@csrf_exempt

def add_workout_view(request):
    if request.method == 'POST':
        workout_name = request.POST.get('workout_name')
        workout_type = request.POST.get('workout_type')
        sets = request.POST.get('sets')
        reps = request.POST.get('reps')
        notes = request.POST.get('notes')

        Workout.objects.create(
            user=request.user,
            workout_name=workout_name,
            workout_type=workout_type,
            sets=sets,
            reps=reps,
            notes=notes
        )

        return redirect('dashboard')  # or any page you want
    return render(request, 'add_workout.html')

def edit_workout_view(request, workout_id):
    workout = get_object_or_404(Workout, id=workout_id, user=request.user)

    if request.method == 'POST':
        form = WorkoutForm(request.POST, instance=workout)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = WorkoutForm(instance=workout)

    return render(request, 'edit.html', {'form': form})


def users_list_view(request):
    users = User.objects.all()
    return render(request, 'users.html', {'users': users})



def delete_workout_view(request, id):
    workout = get_object_or_404(Workout, pk=id)
    workout.delete()
    return redirect('dashboard')

def dashboard_view(request):
    workouts = Workout.objects.filter(user=request.user).order_by('-date')
    return render(request, 'dashboard.html', {'workouts': workouts})


def create_profile_view(request):
    user = request.user

    # If profile already exists, skip
    if hasattr(user, 'profile'):
        return redirect('dashboard')

    if request.method == 'POST':
        form = ProfileForm(request.POST)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = user
            profile.save()
            return redirect('dashboard')
    else:
        form = ProfileForm()

    return render(request, 'create_profile.html', {'form': form})


def view_profile(request):
    try:
        profile = request.user.profile
    except Profile.DoesNotExist:
        return redirect('create_profile')  # fallback if profile not created

    return render(request, 'view_profile.html', {
        'user': request.user,
        'profile': profile
    })

def edit_profile_view(request):
    try:
        profile = request.user.profile
    except Profile.DoesNotExist:
        return redirect('create_profile')

    if request.method == 'POST':
        profile.age = request.POST.get('age')
        profile.height = request.POST.get('height')
        profile.weight = request.POST.get('weight')
        profile.save()
        return redirect('view_profile')

    context = {
        'profile': profile
    }
    return render(request, 'edit_profile.html', context)



def logout_view(request):
    logout(request)
    return redirect('home')