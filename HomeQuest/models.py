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
    uploaded_by = models.ForeignKey( settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='uploaded_houses')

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


class Enquiry(models.Model):
    house = models.ForeignKey(House, on_delete=models.CASCADE, related_name='enquiries')

    tenant = models.ForeignKey( settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='enquiries')

    recipient_email = models.EmailField()
    message = models.TextField()

    status = models.CharField( max_length=20, default='Pending')

    date_sent = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.tenant} - {self.house.name}"


class LandlordRequest(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='landlord_request')
    phone_number = models.CharField(max_length=20)
    reason = models.TextField( help_text="Explain why you want to become a landlord." )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    date_requested = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.status}"



