from  django import forms
from irondecine.models import*
class countactusforms(forms.ModelForm):
    class Meta:
        model=Countactus
        fields='__all__'
    