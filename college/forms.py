from django import forms

from .models import Enquiry


class EnquiryForm(forms.ModelForm):
    # Honeypot: people never see it, simple bots fill it in.
    website = forms.CharField(required=False)

    class Meta:
        model = Enquiry
        fields = ["name", "contact", "message"]

    def clean_website(self):
        if self.cleaned_data.get("website"):
            raise forms.ValidationError("Spam detected.")
        return ""
