from django.db import models
from apps.accounts.models import CustomUser
from django.utils.timezone import now

class Item(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE , null=True , blank=True)
    item_description=models.CharField(max_length=100,blank=True,null=True)
    found_date=models.DateField(default=now, auto_now=False, auto_now_add=False)
    item_name = models.CharField( max_length=50)
    foundAt = models.CharField(max_length=200)
    image=models.ImageField(upload_to="found_items/")
    claim_raised= models.BooleanField(default=False)

    def __str__(self):
        return f"{self.item_name} "