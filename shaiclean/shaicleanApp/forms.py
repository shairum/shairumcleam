from django import forms
from .models import Service, Category, TagPost


class AddServiceForm(forms.ModelForm):
    
    cat = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        empty_label="Категория не выбрана",
        label="Категория",
        required=True
    )
    tags = forms.ModelMultipleChoiceField(
        queryset=TagPost.objects.all(),
        required=False,
        label="Теги",
        widget=forms.CheckboxSelectMultiple
    )
    is_published = forms.ChoiceField(
        choices=Service.Status.choices,
        label="Статус",
        initial=Service.Status.DRAFT,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    class Meta:
        model = Service
        fields = ['title', 'slug', 'description', 'price', 'price_from', 
                  'image', 'cat', 'tags', 'is_published']
        labels = {
            'title': 'Название услуги',
            'slug': 'URL (лагтиница, цифры, дефисы)',
            'description': 'Описание',
            'price': 'Стоимость',
            'price_from': 'Цена от',
            'image': 'Изображение',
            'is_published': 'Опубликовать сразу',
        }
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Например: Генеральная уборка'}),
            'slug': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'generalnaya-uborka'}),
            'description': forms.Textarea(attrs={'class': 'form-textarea', 'rows': 5, 'placeholder': 'Подробное описание услуги...'}),
            'price': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'от 5000 ₽'}),
            'price_from': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
            'is_published': forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
        }
    
    def clean_slug(self):
        slug = self.cleaned_data['slug']
        import re
        if not re.match(r'^[a-zA-Z0-9-]+$', slug):
            raise forms.ValidationError('URL может содержать только латинские буквы, цифры и дефисы')
        return slug
    
    def clean_title(self):
        title = self.cleaned_data['title']
        if len(title) < 3:
            raise forms.ValidationError('Название услуги должно содержать минимум 3 символа')
        return title