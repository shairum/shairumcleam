from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm
from django.contrib.auth import get_user_model
import datetime

User = get_user_model()


class LoginUserForm(AuthenticationForm):
    username = forms.CharField(
        label='Логин или Email', 
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Введите логин или email'})
    )
    password = forms.CharField(
        label='Пароль', 
        widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Введите пароль'})
    )


class RegisterUserForm(UserCreationForm):
    username = forms.CharField(
        label='Логин', 
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Придумайте логин'})
    )
    email = forms.CharField(
        label='Email', 
        widget=forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Ваш email адрес'})
    )
    first_name = forms.CharField(
        label='Имя', 
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Ваше имя'})
    )
    last_name = forms.CharField(
        label='Фамилия', 
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Ваша фамилия'})
    )
    password1 = forms.CharField(
        label='Пароль', 
        widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Придумайте пароль'})
    )
    password2 = forms.CharField(
        label='Повтор пароля', 
        widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Повторите пароль'})
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2']

    def clean_email(self):
        """Проверка уникальности email"""
        email = self.cleaned_data['email']
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Такой Email уже зарегистрирован!")
        return email


class ProfileUserForm(forms.ModelForm):
    username = forms.CharField(
        disabled=True, 
        label='Логин', 
        widget=forms.TextInput(attrs={'class': 'form-input'})
    )
    email = forms.CharField(
        disabled=True, 
        label='Email', 
        widget=forms.EmailInput(attrs={'class': 'form-input'})
    )
    first_name = forms.CharField(
        label='Имя', 
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-input'})
    )
    last_name = forms.CharField(
        label='Фамилия', 
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-input'})
    )
    
    this_year = datetime.date.today().year
    date_birth = forms.DateField(
        label='Дата рождения',
        required=False,
        widget=forms.SelectDateWidget(
            years=tuple(range(this_year - 100, this_year - 5)),
            attrs={'class': 'form-select'}
        )
    )

    class Meta:
        model = User
        fields = ['photo', 'username', 'email', 'date_birth', 'first_name', 'last_name']


class UserPasswordChangeForm(PasswordChangeForm):
    old_password = forms.CharField(
        label='Старый пароль', 
        widget=forms.PasswordInput(attrs={'class': 'form-input'})
    )
    new_password1 = forms.CharField(
        label='Новый пароль', 
        widget=forms.PasswordInput(attrs={'class': 'form-input'})
    )
    new_password2 = forms.CharField(
        label='Подтверждение пароля', 
        widget=forms.PasswordInput(attrs={'class': 'form-input'})
    )