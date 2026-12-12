import uuid

from django.conf import settings
from django.db import models



def generate_unique_path(instance, filename):
    ext = filename.split('.')[-1]  #jane.png ['jane' , 'png']
    newfilename = f'{uuid.uuid4()}.{ext}'
    return f'products/{newfilename}'


TYPE = [
    ('Single_room', 'Single room'),
    ('Bedsitter','Bedsitter' ),
    ('1 Bedroom', '1 Bedroom' ),
    ('2 Bedroom', '2 Bedroom' ),
]
# Create your models here.
class House(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    type = models.CharField(max_length=200, choices=TYPE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    location = models.CharField(max_length=200)
    picture = models.ImageField(upload_to='houses', default='houses/default.pg')
    amenities = models.TextField()
    is_available = models.BooleanField(default=True)
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'houses'



class Favorite(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='favorites')
    house = models.ForeignKey(House, on_delete=models.CASCADE, related_name='favorited_by')
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint( fields=['user', 'house'], name='unique_user_house_favorite')]

    def __str__(self):
        return f"{self.user} - {self.house.name}"


