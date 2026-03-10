from django.db import models

# Create your models here.
class Opportunity(models.Model):
    title = models.CharField(max_length=200)
    type = models.CharField(max_length=100)
    location = models.CharField(max_length=200)
    link = models.URLField()

    def __str__(self):
        return self.title


class Employer(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    skills_needed = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Portfolio(models.Model):

    name = models.CharField(max_length=200)

    profile_image = models.ImageField(
        upload_to="profiles/",
        blank=True,
        null=True
    )

    bio = models.TextField(blank=True)

    skills = models.CharField(max_length=300)

    projects = models.TextField()

    education = models.CharField(max_length=200, blank=True)

    experience = models.TextField(blank=True)

    github = models.URLField(blank=True)

    linkedin = models.URLField(blank=True)

    website = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
