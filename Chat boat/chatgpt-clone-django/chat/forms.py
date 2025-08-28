from django import forms

class ChatForm(forms.Form):
    user_message = forms.CharField(widget=forms.Textarea, label='Your Message', max_length=1000)