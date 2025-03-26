from django import forms
from .models import Item

class ItemSubmission(forms.ModelForm):
    class Meta:
        model = Item
        fields = ['item_name', 'foundAt', 'item_description','found_date','image',]

        widgets={
            'item_name' : forms.TextInput(attrs={"class": "form-control",'placeholder':'Item Name'}),
            'foundAt' : forms.TextInput(attrs={"class": "form-control",'placeholder':'Item Found At'}),
            'item_description' : forms.TextInput(attrs={"class": "form-control",'placeholder':'If any'}),
            'found_date':forms.DateInput(attrs={"class": "form-control", "placeholder": "Item Found At", "type": "date"})




        }