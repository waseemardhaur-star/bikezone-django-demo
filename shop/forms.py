"""
TOPIC: Django Forms.
- forms.Form      -> fields you define by hand (ContactForm below).
- forms.ModelForm -> fields generated automatically from a model
                     (TestRideBookingForm, ReviewForm, SignUpForm below).
Both give you: HTML rendering, server-side validation, and cleaned data.
"""
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Review, TestRideBooking


class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea, max_length=1000)

    def clean_message(self):
        # TOPIC: clean_<fieldname> -- per-field custom validation. Runs
        # automatically when form.is_valid() is called.
        message = self.cleaned_data["message"]
        if len(message.strip()) < 10:
            raise forms.ValidationError("Please write at least 10 characters.")
        return message


class TestRideBookingForm(forms.ModelForm):
    class Meta:
        model = TestRideBooking
        fields = ["full_name", "email", "phone", "preferred_date", "message"]
        widgets = {
            "preferred_date": forms.DateInput(attrs={"type": "date"}),
            "message": forms.Textarea(attrs={"rows": 3}),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["rating", "comment"]
        widgets = {"comment": forms.Textarea(attrs={"rows": 2})}


class SignUpForm(UserCreationForm):
    """TOPIC: subclassing a built-in form (inheritance again) to add an
    extra field on top of what UserCreationForm already provides."""

    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]
