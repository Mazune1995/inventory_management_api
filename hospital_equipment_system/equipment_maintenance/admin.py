from django.contrib import admin
from django.contrib.admin.sites import AlreadyRegistered
from .models import User, Department, Equipment, MaintenanceRecord, ActivityLog

# Safe registration to avoid AlreadyRegistered errors
for model in [User, Department, Equipment, MaintenanceRecord, ActivityLog]:
    try:
        admin.site.register(model)
    except AlreadyRegistered:
        pass

