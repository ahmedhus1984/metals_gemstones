from django import forms


class PersonForm(forms.Form):
  name = forms.CharField(max_length=100, required=True, label="Your Name:")
  age = forms.IntegerField(min_value=0, label="How old are you?") #required=True by default
  job = forms.CharField(max_length=100, required=False, label="Whats your gig?")
