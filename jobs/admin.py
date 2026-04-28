# admin.py is the file where you tell Django:
# "show these models in the admin panel so I can manage them visually"

from django.contrib import admin
# This imports Django's admin toolbox — required to register anything in the admin panel.

from .models import Company, Job, Application
# The dot in ".models" means "from THIS same folder (jobs app), import from models.py"
# We're bringing in all 3 models we built so we can register them below.


# @admin.register(Company) is called a "decorator" in Python.
# A decorator modifies or enhances the class/function below it.
# Here it means: "register the Company model with these display settings"
# It's a cleaner way of writing: admin.site.register(Company, CompanyAdmin)
@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
# ModelAdmin is Django's class that controls HOW a model appears in the admin panel.
# By inheriting from it we get all default admin behaviour, then we customize on top.

    list_display = ('name', 'owner', 'location', 'created_at')
    # list_display controls which COLUMNS appear on the list page in admin.
    # When you open the Companies section, you'll see a table with these 4 columns.
    # Without this, admin would only show the __str__ value (just the name).

    search_fields = ('name', 'location')
    # Adds a search bar at the top of the Companies list page.
    # You'll be able to search companies by name or location.


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):

    list_display = ('title', 'company', 'location', 'job_type', 'is_active', 'created_at')
    # Shows these columns when listing all jobs in the admin panel.

    list_filter = ('job_type', 'is_active')
    # Adds a filter sidebar on the right side of the jobs list.
    # You can click "Full Time" or "Active" to filter jobs instantly.
    # Very useful when you have many jobs in the database.

    search_fields = ('title', 'location')
    # Lets you search jobs by their title or location.


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):

    list_display = ('applicant', 'job', 'status', 'applied_at')
    # Shows these columns on the applications list page.

    list_filter = ('status',)
    # Filter sidebar to filter applications by their status —
    # pending, reviewed, accepted or rejected.
    # Note the comma after 'status' — that's required in Python
    # to tell it this is a list/tuple with one item, not just brackets.

    search_fields = ('applicant__username', 'job__title')
    # The double underscore __ is Django's way of "reaching into" a related model.
    # "applicant__username" means: search by the username of the linked User.
    # "job__title" means: search by the title of the linked Job.
    # This is a very important Django pattern you'll use everywhere.