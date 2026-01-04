from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class RegisterForm(UserCreationForm):
  
    email = forms.EmailField(
        required=True,
        label="Email",
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email'
        })
    )
    first_name = forms.CharField(
        max_length=30,
        required=False,
        label="First name",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Your first name (optional)'
        })
    )
    last_name = forms.CharField(
        max_length=30,
        required=False,
        label="Last name",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Your last name (optional)'
        })
    )
    
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password1', 'password2')

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter a username'
            }),
        }
        labels = {
            'username': 'Username',
            'password1': 'Password',
            'password2': 'Confirm password',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
      
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter a password'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirm your password'
        })


from django.contrib.auth.forms import AuthenticationForm

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label="Username",
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your username',
            'autofocus': True
        })
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your password'
        })
    )



class AssignmentForm(forms.Form):
    content = forms.CharField(
        label="Your solution",
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 10,
            'placeholder': 'Write your solution here...'
        }),
        help_text="Explain in detail how you solved this assignment"
    )

