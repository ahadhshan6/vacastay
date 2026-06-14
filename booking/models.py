from django.db import models
from django.contrib.auth.models import User


# =========================================
# RESORT MODEL
# =========================================

class Resort(models.Model):

    name = models.CharField(
        max_length=200
    )

    location = models.CharField(
        max_length=250
    )

    rating = models.FloatField(
        default=5
    )

    price = models.IntegerField(
        default=0
    )

    description = models.TextField()

    image = models.ImageField(
        upload_to='resorts/'
    )

    premium = models.BooleanField(
        default=True
    )

    wifi = models.BooleanField(
        default=True
    )

    pool = models.BooleanField(
        default=True
    )

    parking = models.BooleanField(
        default=True
    )

    restaurant = models.BooleanField(
        default=True
    )

    spa = models.BooleanField(
        default=False
    )

    is_new = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def average_rating(self):

        reviews = self.reviews.all()

        if reviews.exists():

            total = 0

            for review in reviews:
                total += review.rating

            return round(total / reviews.count(), 1)

        return 0

    def __str__(self):

        return self.name


# =========================================
# MULTIPLE RESORT IMAGES
# =========================================

class ResortImage(models.Model):

    resort = models.ForeignKey(
        Resort,
        on_delete=models.CASCADE,
        related_name='images'
    )

    image = models.ImageField(
        upload_to='resort_gallery/'
    )

    def __str__(self):

        return f"{self.resort.name} Gallery Image"


# =========================================
# BOOKING MODEL
# =========================================

class Booking(models.Model):

    PAYMENT_STATUS = (

        ('Pending', 'Pending'),

        ('Paid', 'Paid'),

    )

    PAYMENT_METHODS = (

        ('UPI', 'UPI'),

        ('Card', 'Card'),

        ('Net Banking', 'Net Banking'),

        ('Cash', 'Cash'),

    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    resort = models.ForeignKey(
        Resort,
        on_delete=models.CASCADE
    )

    check_in = models.DateField()

    check_out = models.DateField()

    guests = models.IntegerField(
        default=1
    )

    total_price = models.IntegerField()

    payment_status = models.CharField(
        max_length=30,
        choices=PAYMENT_STATUS,
        default='Pending'
    )

    payment_method = models.CharField(
        max_length=30,
        choices=PAYMENT_METHODS,
        default='UPI'
    )

    booked_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return f"{self.user.username} - {self.resort.name}"


# =========================================
# REVIEW MODEL
# =========================================

class Review(models.Model):

    resort = models.ForeignKey(
        Resort,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    rating = models.IntegerField(
        default=5
    )

    comment = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return f"{self.user.username} Review"


# =========================================
# FAVOURITES
# =========================================

class Favourite(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    resort = models.ForeignKey(
        Resort,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return f"{self.user.username} Favourite"


# =========================================
# PACKAGES
# =========================================

class Package(models.Model):

    title = models.CharField(
        max_length=200
    )

    description = models.TextField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    image = models.ImageField(
        upload_to='packages/',
        blank=True,
        null=True
    )

    def __str__(self):

        return self.title


# =========================================
# NOTIFICATIONS
# =========================================

class Notification(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    message = models.CharField(
        max_length=255
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.message