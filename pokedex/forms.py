from django import forms
from .models import Album, Artist

class AlbumForm(forms.ModelForm):
    class Meta:
        model =Album
        fields = '__all__'
        labels = {
            'name':'Nombre',
            'type': 'Tipo',
            'height': 'Altura',
            'weight': 'Peso',
            'trainer': 'Entrenador',
            'picture': 'Foto'

        }
        widgets = {
    'name': forms.TextInput(attrs={'class': 'form-control'}),
    'type': forms.Select(attrs={'class': 'form-control'}),
    'height': forms.NumberInput(attrs={'class': 'form-control'}),
    'weight': forms.NumberInput(attrs={'class': 'form-control'}),
    'trainer': forms.Select(attrs={'class': 'form-control'}),
    'picture': forms.ClearableFileInput(attrs={'class': 'form-control'}),


}
class ArtistForm(forms.ModelForm):       
    class Meta:
        model = Artist
        fields = '__all__'
        labels = {
            'first_name': 'Nombre',
            'last_name': 'Apellido',
            'birth_date': 'Fecha de Nacimiento',
            'level': 'Nivel'
        }
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'birth_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'level': forms.NumberInput(attrs={'class': 'form-control'}),
        }
