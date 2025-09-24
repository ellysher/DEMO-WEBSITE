from django.db import models

# Create your models here.
from django.db import models

class QuoteRequest(models.Model):
    ELECTRIC_BILL_CHOICES = [
        ("<1000", "Below Ksh 1000"),
        ("1000-2500", "Ksh 1,000 - 2,500"),
        ("2500-5000", "Ksh 2,500 - 5,000"),
        ("5000-10000", "Ksh 5,000 - 10,000"),
        ("10000-50000", "Ksh 10,000 - 50,000"),
        (">50000", "Over Ksh 50,000"),
    ]

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    location = models.CharField(max_length=200)
    monthly_bill = models.CharField(max_length=20, choices=ELECTRIC_BILL_CHOICES)

    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.phone}"
