from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class Users(AbstractUser):
    name = models.CharField(max_length=200, null=True, blank=True)
    email = models.EmailField(unique=True,blank=True,null=True)
    phone = models.CharField(max_length=15, null=True, blank=True)
    address = models.TextField()
    city = models.CharField(max_length=100, null=True, blank=True)
    state = models.CharField(max_length=100, null=True, blank=True)
    country = models.CharField(max_length=100, null=True, blank=True, choices = (
        ('NEP', 'Nepal'),
        ('USA', 'United States'),
        ('CAN', 'Canada'), 
        ('UK', 'United Kingdom'),
        ('AUS', 'Australia'),
        ('IND', 'India'),
        ('OTHER', 'Other'),
        ))
    zip_code = models.CharField(max_length=10, null=True, blank=True)
    profile_pic = models.ImageField(upload_to='profile_pics/', null=True, blank=True)
    account_status = models.CharField(max_length=50, default='active', choices=(
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('suspended', 'Suspended'),
        ('blocked', 'Blocked'),
    ))
    role = models.CharField(max_length=50, default='customer', choices=(
        ('admin', 'Admin'),
        ('user', 'User'),
        ('customer', 'Customer'),
        ('supplier', 'Supplier'),
        ('manager', 'Manager'),
        ('staff', 'Staff'),
    ))
    dob = models.DateField(null=True, blank=True)
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=50)
    social_media_link = models.JSONField(null=True, blank=True)  # To store links to social media profiles
    additional_details = models.JSONField(null=True, blank=True)  # For any extra information
    language = models.CharField(max_length=50, default='en', choices=(
        ('np', 'Nepali'),
        ('en', 'English'),
        ('es', 'Spanish'),
        ('fr', 'French'),
        ('de', 'German'),
        ('zh', 'Chinese'),
        ('jp', 'Japanese'),
        ('ru', 'Russian'),
        ('other', 'Other'),
    ))
    department = models.CharField(max_length=100, null=True, blank=True, choices=(
        ('sales', 'Sales'), 
        ('marketing', 'Marketing'),
        ('development', 'Development'),
        ('hr', 'Human Resources'),
        ('finance', 'Finance'),
        ('support', 'Support'),
        ('other', 'Other'),
    ))
    designation = models.CharField(max_length=100, null=True, blank=True, choices=(
        ('intern', 'Intern'),
        ('junior', 'Junior'),
        ('senior', 'Senior'),
        ('lead', 'Lead'),
        ('manager', 'Manager'),
        ('director', 'Director'),
        ('vp', 'Vice President'),
        ('c-level', 'C-Level Executive'),
        ('other', 'Other'),
    ))
    time_zone = models.CharField(max_length=50, default='UTC', choices=(    
        ('UTC', 'UTC'),
        ('GMT', 'GMT'),
        ('CST', 'CST'),
        ('EST', 'EST'),
        ('PST', 'PST'),
        ('MST', 'MST'),
        ('IST', 'IST'),
        ('CET', 'CET'),
        ('EET', 'EET'),
        ('other', 'Other'),
    ))
    last_login = models.DateTimeField(null=True, blank=True)
    last_device = models.CharField(max_length=200, null=True, blank=True)
    last_ip = models.GenericIPAddressField(null=True, blank=True)
    last_location = models.CharField(max_length=200, null=True, blank=True)
    currency = models.CharField(max_length=10, default='USD', choices=(
        ('NPR', 'Nepalese Rupee'),  
        ('USD', 'US Dollar'),
        ('EUR', 'Euro'),
        ('GBP', 'British Pound'),
        ('INR', 'Indian Rupee'),
        ('AUD', 'Australian Dollar'),
        ('CAD', 'Canadian Dollar'),
        ('JPY', 'Japanese Yen'),
        ('CNY', 'Chinese Yuan'),
        ('other', 'Other'),
    ))
    domain_user_id = models.CharField(max_length=100, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
