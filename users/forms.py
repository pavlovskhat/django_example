from django import forms


class RegisterForm(forms.Form):
	"""
	Register form
	"""
	username = forms.CharField(max_length=50)
	password = forms.CharField(widget=forms.PasswordInput())
	password_conf = forms.CharField(label="Password Confirm", widget=forms.PasswordInput())
