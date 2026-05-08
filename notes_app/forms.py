from django import forms
from notes_app.models import NOTES


class Create_Note(forms.ModelForm):
  class Meta:
    model = NOTES
    fields = ['title','content']