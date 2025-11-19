from django.forms import ModelForm
from .models import Sbook
class Sform(ModelForm):
    class Meta:
        model = Sbook
        fields='__all__'