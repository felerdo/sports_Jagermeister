from django.db import models

# Create your models here.


class PowerCategory(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.title}"


class WeightCategory(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.title}"

class Coach(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=8,decimal_places=2)
    power_category = models.ForeignKey(PowerCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name='coaches')
    weight_category = models.ForeignKey(WeightCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name='coaches')

    def __str__(self):
        return f"{self.last_name} {self.first_name}"


class Visitor(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    iphone_number = models.CharField(max_length=13)
    date_birth = models.DateField()
    coach = models.ForeignKey(WeightCategory, on_delete=models.SET_NULL, null=True, blank=True,
                                        related_name='visitors')

    def __str__(self):
        return f"{self.last_name} {self.first_name}"
