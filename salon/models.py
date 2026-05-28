from django.db import models

class Service(models.Model):
    CATEGORY_CHOICES = [
        ('hair', 'Hair'),
        ('skin', 'Skin & Face'),
        ('nails', 'Nails'),
        ('spa', 'Spa & Wellness'),
    ]
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='hair')
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    duration = models.IntegerField(help_text="Duration in minutes")
    is_featured = models.BooleanField(default=False)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['category', 'name']


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    SERVICE_CHOICES = [
        ('haircut', 'Haircut & Styling'),
        ('coloring', 'Hair Coloring'),
        ('facial', 'Facial Treatment'),
        ('manicure', 'Manicure'),
        ('pedicure', 'Pedicure'),
        ('massage', 'Relaxation Massage'),
        ('bridal', 'Bridal Package'),
        ('keratin', 'Keratin Treatment'),
    ]
    client_name = models.CharField(max_length=100)
    client_email = models.EmailField()
    client_phone = models.CharField(max_length=20)
    service = models.CharField(max_length=50, choices=SERVICE_CHOICES)
    date = models.DateField()
    time = models.TimeField()
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.client_name} – {self.service} on {self.date}"

    class Meta:
        ordering = ['-date', '-time']


class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    text = models.TextField()
    rating = models.IntegerField(default=5)
    service = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} – {self.rating}★"
