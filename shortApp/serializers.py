from rest_framework import serializers
from django.contrib.auth.models import User


class RegisterSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True,max_length=12)
  

    class Meta:
        model=User
        fields=["first_name","last_name","username","email","password"]

def validate(self,data):
    if data['password']!= data["confirm_password"]:
        raise serializers.ValidationError(
           { "password":"password do not match"}
        )
    return data

def create(self,validated_data):
    password=validated_data.pop("password")
    user=User.objects.create(password=password,**validated_data)
    return user

