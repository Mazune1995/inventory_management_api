from django.db import models
from django.contrib.auth.models import AbstractUser

# -------------------
# Custom User Model
# -------------------
class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('staff', 'Staff'),
        ('technician', 'Technician'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='staff')

    def __str__(self):
        return self.username


# -------------------
# Department Model
# -------------------
class Department(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.name


# -------------------
# Equipment Model
# -------------------
class Equipment(models.Model):
    STATUS_CHOICES = (
        ('available', 'Available'),
        ('in_use', 'In Use'),
        ('maintenance', 'Maintenance'),
        ('retired', 'Retired'),
    )

    name = models.CharField(max_length=255)
    serial_number = models.CharField(max_length=100, unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="equipments")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    purchase_date = models.DateField()
    warranty_expiry = models.DateField()
    location = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.name} ({self.serial_number})"


# -------------------
# Maintenance Record Model
# -------------------
class MaintenanceRecord(models.Model):
    MAINTENANCE_TYPE_CHOICES = (
        ('preventive', 'Preventive'),
        ('corrective', 'Corrective'),
        ('inspection', 'Inspection'),
    )

    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE, related_name="maintenance_records")
    type = models.CharField(max_length=50, choices=MAINTENANCE_TYPE_CHOICES)
    description = models.TextField()
    date = models.DateField()
    performed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="maintenance_performed")
    next_due_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.type} maintenance for {self.equipment.name} on {self.date}"


# -------------------
# Activity Log Model
# -------------------
class ActivityLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="activity_logs")
    action = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now_add=True)
    equipment = models.ForeignKey(Equipment, on_delete=models.SET_NULL, null=True, blank=True, related_name="activity_logs")

    def __str__(self):
        if self.equipment:
            return f"{self.user.username} {self.action} on {self.equipment.name} at {self.timestamp}"
        return f"{self.user.username} {self.action} at {self.timestamp}"

