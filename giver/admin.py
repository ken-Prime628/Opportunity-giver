from django.contrib import admin

# Register your models here.

from .models import Portfolio, Opportunity, Employer


@admin.register(Portfolio)
class PortfolioAdmin(admin.ModelAdmin):

    list_display = ("name", "skills", "created_at")
    search_fields = ("name", "skills")


@admin.register(Opportunity)
class OpportunityAdmin(admin.ModelAdmin):

    list_display = ("title", "type", "location")
    search_fields = ("title", "type")


@admin.register(Employer)
class EmployerAdmin(admin.ModelAdmin):

    list_display = ("name", "skills_needed", "email")
