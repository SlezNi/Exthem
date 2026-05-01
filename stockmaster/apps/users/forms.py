from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm


class StyledAuthFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', 'form-control')


class RegisterForm(StyledAuthFormMixin, UserCreationForm):
    email = forms.EmailField(required=True)
    field_order = ['username', 'email', 'password1', 'password2']

    class Meta(UserCreationForm.Meta):
        fields = ('username',)

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class LoginForm(StyledAuthFormMixin, AuthenticationForm):
    pass
