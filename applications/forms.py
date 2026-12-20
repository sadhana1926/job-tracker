from datetime import date

from django import forms
from .models import Application


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = [
            'company', 'role', 'location', 'job_link',
            'status', 'date_applied', 'notes',
        ]
        widgets = {'date_applied': forms.DateInput(attrs={'type': 'date'})}

    def clean_date_applied(self):
        d = self.cleaned_data['date_applied']
        if d and d > date.today():
            raise forms.ValidationError("Date applied can't be in the future.")
        return d

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['date_applied'].widget.attrs['max'] = date.today().isoformat()


