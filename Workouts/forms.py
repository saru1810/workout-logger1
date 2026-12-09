from django import forms
from .models import Profile
from .models import Workout

class WorkoutForm(forms.ModelForm):
    class Meta:
        model = Workout
        fields = ['workout_name', 'workout_type', 'sets', 'reps', 'notes']
        widgets = {
            'workout_name': forms.TextInput(attrs={'placeholder': 'Eg: Bench Press'}),
            'reps': forms.TextInput(attrs={'placeholder': 'Eg: 100kg x 5'}),
            'notes': forms.Textarea(attrs={'placeholder': 'Eg: Felt strong today.'}),
        }
class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio', 'age', 'gender', 'height', 'weight']  # add your field