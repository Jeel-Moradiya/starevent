from django import forms
from .models import *

class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['title', 'description', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Write description...'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

class GalleryForm(forms.ModelForm):
    class Meta:
        model = Gallery
        fields = ['title', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title'}),
            
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }


class HomeForm(forms.ModelForm):
    class Meta:
        model = Home
        fields = ['title', 'description', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Write description...'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }


class EventaddForm(forms.ModelForm):
    class Meta:
        model = Eventadd
        fields = ['title','location', 'description', 'image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter title'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter location'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Write description...'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }


class EventimageaddForm(forms.ModelForm):
    class Meta:
        model = Eventimage
        fields = ['image']
        widgets = {
              'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }




class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = [
            'title',
            'location',
            'category',
            'description',
            'date',
            'start_time',
            'end_time',
            'status',
            'image',
            'capacity',
            'contact_email',
            'is_featured',
            'price',
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter title'
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter location'
            }),
            'category': forms.Select(attrs={
                'class': 'form-control'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write event description...'
            }),
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'start_time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-control'
            }),
            'end_time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-control'
            }),
            'status': forms.Select(attrs={
                'class': 'form-control'
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
            'capacity': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter max capacity'
            }),
            'contact_email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter contact email'
            }),
            'is_featured': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
                
            }),
            'price': forms.NumberInput(attrs={'class':'form-control','placeholder':'Ticket price','step':'0.01'}),
        }