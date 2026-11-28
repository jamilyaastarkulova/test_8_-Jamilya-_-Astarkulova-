from django import forms

from webapp.models import Review


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['text', 'mark', 'created_at', 'updated_at', 'is_moderated']
