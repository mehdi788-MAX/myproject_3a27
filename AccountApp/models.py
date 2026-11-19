from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import Minlengthvalidator,maxlengthvalidator
from 
# Create your models here.
class user(abstractuser):
    pass
class doctor(User):
    license_number=models.CharField(max_length=6,unique=True)
    phone = models.CharField(max_length=8)
    created_at=models.DateTimeFiled(auto_now_add=True)
    updated_at= models.DatetimeFiled(auto_now=True)
    specialities =models.ManyToManyFiled(
        speciality
        releated_names="doctors ",
    )
def validate_birth_date(v):
    if v>timezone.localdate():
class patient(user):
    national_id=models.Charfield(max_length=6,unique=True)
    phone=models.Charfield(max_length=8)
    birth_date = models.DateField(validator=[])
    created_at=models.DateTimeFiled(auto_now_add=True)
    updated_at= models.DatetimeFiled(auto_now=True)

class speciality(models.model):
    name=models.Charfield(max_length=255)
    created_at=models.DateTimeFiled(auto_now_add=True)
    updated_at= models.DatetimeFiled(auto_now=True)