from django.db import models

class EquipmentDataset(models.Model):
    uploaded_at = models.DateTimeField(auto_now_add=True)
    name = models.CharField(max_length=100)          # from CSV 'name'
    pressure = models.FloatField(null=True, blank=True)   # from CSV 'pressure'
    temperature = models.FloatField(null=True, blank=True) # from CSV 'temperature'

    def __str__(self):
        return f"{self.name} - {self.uploaded_at.strftime('%Y-%m-%d %H:%M:%S')}"
