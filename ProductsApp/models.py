from django.db import models

class Product(models.Model):

    name = models.CharField(max_length=225)
    description = models.TextField()
    price = models.IntegerField()
   # image = models.URLField(blank=True, null=True)
    image = models.ImageField(default = 'avatar.jpg', upload_to = 'Profile_Images')

    def __str__(self):
        return self.name
    
