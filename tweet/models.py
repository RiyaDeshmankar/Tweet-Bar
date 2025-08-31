from django.db import models
from django.contrib.auth.models import User

class Tweet(models.Model):
    
    user= models.ForeignKey(User, on_delete=models.CASCADE)
    # ForeignKey means many tweets can belong to one user
    # on_delete=models.CASCADE means if user gets deleted all its tweets are deleted too
    # CASCADE- delets all the related data of a particular model
    
    text= models.TextField(max_length=240)
    # stores tweet content,TextField stores more content than CharField 
    
    photo= models.ImageField(upload_to='tweets/', blank=True,null=True)
    # optional to add photos in the tweet, 
    # blank=True,null=True used for optional
    
    created_at= models.DateTimeField(auto_now_add=True)
    # records date and time
   
    updated_At=models.DateTimeField(auto_now=True)
    # updates date timw whenever it is saved
    
    def __str__(self):
        return f'{self.user.username}-{self.text[:10]}'
    
    