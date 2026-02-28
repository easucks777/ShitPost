from django import forms

class SuggestNewsForm(forms.Form):
    contact = forms.CharField(
        label="Контактные данные",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Email или Telegram'})
    )
    source = forms.URLField(
        label="Ссылка на источник/фото/видео",
        widget=forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://...'})
    )
    description = forms.CharField(
        label="Описание происходящего",
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Опишите трэш в деталях...'})
    )