from django.db import models

class Order(models.Model):
    PRODUCT_CHOICES = [
        ("vodka", "Vodka"),
        ("rum", "Rum"),
        ("whisky", "Whisky"),
        ("gin", "Gin"),
        ("beer", "Beer & Coolers"),
        ("cider", "Cider"),
        ("wine", "Champagne & Wine"),
        ("softdrinks", "Soft Drinks & Mixers"),
        ("smokes", "Smokes Delivery Calgary"),
    ]

    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    product = models.CharField(max_length=50, choices=PRODUCT_CHOICES)
    variant = models.CharField(max_length=100, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.product} ({self.created_at.date()})"
