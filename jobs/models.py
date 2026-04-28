# Django is made up of many built-in tools. To use them, you have to "import" them.
# Think of importing like going to a toolbox and picking out the tools you need.

from django.db import models
# "django.db" is Django's database toolbox.
# "models" is the specific tool inside that toolbox that lets us create database tables.
# Without this line, we can't define any database structure at all.

from django.contrib.auth.models import User
# Django comes with a built-in User system (username, password, email etc).
# Instead of building a user table from scratch, we borrow Django's ready-made one.
# This line says: "go into Django's auth toolbox and bring me the User model"
# We'll use this User later to link companies and applications to real user accounts.


# ============================================================
# MODEL 1 — Company
# ============================================================

class Company(models.Model):
# "class" is how you define/create something in Python.
# "Company" is the name we're giving this blueprint.
# "models.Model" means this class is a DATABASE TABLE.
# Every model (database table) in Django must inherit from models.Model.
# Think of this whole class as a blueprint for what a Company looks like in the database.

    owner = models.OneToOneField(User, on_delete=models.CASCADE)
    # This creates a column called "owner" in the Company table.
    # OneToOneField means: ONE company belongs to ONE user. Not two users, not zero. Exactly one.
    # Think of it like a marriage — one person, one company.
    # "User" is what we're linking to — Django's built-in user table.
    # "on_delete=models.CASCADE" means: if the User is deleted, delete their Company too.
    # CASCADE = "if the parent dies, the child dies too"

    name = models.CharField(max_length=200)
    # CharField is used for short text — like a name, title, city etc.
    # max_length=200 means this text cannot be longer than 200 characters.
    # This will be the company's name e.g "Google" or "Safaricom"

    description = models.TextField()
    # TextField is used for LONG text — paragraphs, full descriptions.
    # Unlike CharField, TextField has no max length limit.
    # This is where a company writes a paragraph about what they do.

    location = models.CharField(max_length=200)
    # Another short text field, this time for where the company is located.
    # e.g "Nairobi, Kenya" or "Remote"

    website = models.URLField(blank=True)
    # URLField is specifically for website links. Django will validate that it looks like a URL.
    # "blank=True" means this field is OPTIONAL — a company doesn't have to provide a website.
    # Without blank=True, Django would refuse to save a company with no website.

    logo = models.ImageField(upload_to='company_logos/', blank=True)
    # ImageField lets users upload an image file (jpg, png etc).
    # "upload_to='company_logos/'" means uploaded logos will be saved in a folder called company_logos.
    # "blank=True" again makes it optional — not every company must upload a logo.
    # This is why we installed Pillow — ImageField needs Pillow to process images.

    created_at = models.DateTimeField(auto_now_add=True)
    # DateTimeField stores a date AND time e.g "2026-04-28 10:30:00"
    # "auto_now_add=True" means Django will AUTOMATICALLY fill this in
    # with the current date and time when the company is first created.
    # You never have to set this manually — Django handles it for you.

    def __str__(self):
    # This is a special method (function inside a class) in Python.
    # "__str__" means "how should this object be represented as text/string?"
    # Django's admin panel uses this to display objects in a human-readable way.
        return self.name
        # So when Django needs to show a Company object, it will just show its name.
        # e.g instead of showing "Company object (1)", it shows "Safaricom"

    class Meta:
    # Meta is a special inner class that gives Django EXTRA INSTRUCTIONS about this model.
    # It doesn't create a column — it just configures behaviour.
        verbose_name_plural = 'Companies'
        # By default Django would name the plural of "Company" as "Companys" which is wrong.
        # This line tells Django: "the correct plural is Companies"
        # You'll see this in the admin panel.


# ============================================================
# MODEL 2 — Job
# ============================================================

class Job(models.Model):
# Same pattern as Company — this is a blueprint for a Job listing in the database.

    JOB_TYPE_CHOICES = [
    # This is just a Python list — it's NOT a database column.
    # It defines the ALLOWED OPTIONS for the job_type field below.
    # Each item in the list is a pair: ('value_stored_in_db', 'Human readable label')
        ('full_time', 'Full Time'),
        # 'full_time' is what gets saved in the database
        # 'Full Time' is what the user sees on the screen
        ('part_time', 'Part Time'),
        ('contract', 'Contract'),
        ('internship', 'Internship'),
    ]

    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='jobs')
    # ForeignKey means: ONE company can have MANY jobs.
    # Think of it like a mother and children — one mother, many children.
    # This is different from OneToOneField which was one-to-one (like a marriage).
    # "Company" is what we're linking to — the Company model we defined above.
    # "on_delete=models.CASCADE" — if the Company is deleted, all its Jobs are deleted too.
    # "related_name='jobs'" — this gives us a shortcut. Later in code we can write:
    #   company.jobs.all()   ← this fetches all jobs belonging to a company
    # Without related_name, Django would auto-generate an awkward name instead.

    title = models.CharField(max_length=200)
    # Short text for the job title e.g "Senior Python Developer" or "UI Designer"

    description = models.TextField()
    # Long text describing the job — responsibilities, requirements etc.

    location = models.CharField(max_length=200)
    # Where the job is based e.g "Nairobi" or "Remote" or "Mombasa"

    job_type = models.CharField(max_length=20, choices=JOB_TYPE_CHOICES)
    # CharField again, but this time with "choices=" attached.
    # "choices=JOB_TYPE_CHOICES" means only the 4 options we defined above are allowed.
    # Django will enforce this — you can't save "casual" or "freelance" unless it's in the list.
    # max_length=20 just needs to be long enough for the longest value e.g 'internship' = 10 chars.

    salary = models.CharField(max_length=100, blank=True)
    # Short text for salary e.g "KES 80,000/month" or "Negotiable"
    # blank=True makes it optional — not all job postings reveal their salary.

    is_active = models.BooleanField(default=True)
    # BooleanField stores only True or False — like a yes/no switch.
    # "default=True" means when a new job is created, it is active by default.
    # This lets employers deactivate a job listing without deleting it.

    created_at = models.DateTimeField(auto_now_add=True)
    # Same as before — automatically saves the date and time the job was posted.

    def __str__(self):
        return f"{self.title} at {self.company.name}"
        # f"..." is called an f-string in Python — it lets you embed variables inside text.
        # self.title = the job's title e.g "Backend Developer"
        # self.company.name = the name of the linked company e.g "Andela"
        # So this returns something like: "Backend Developer at Andela"
        # This is what you'll see in the Django admin panel for each job.


# ============================================================
# MODEL 3 — Application
# ============================================================

class Application(models.Model):
# Blueprint for a job application — when a job seeker applies for a job.

    STATUS_CHOICES = [
    # Same pattern as JOB_TYPE_CHOICES — a list of allowed values for the status field.
        ('pending', 'Pending'),      # Application just submitted, not yet looked at
        ('reviewed', 'Reviewed'),    # Employer has seen it
        ('accepted', 'Accepted'),    # Applicant got the job!
        ('rejected', 'Rejected'),    # Applicant was turned down
    ]

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    # ForeignKey to Job — one job can receive MANY applications.
    # If the job is deleted, all its applications are deleted too (CASCADE).
    # related_name='applications' lets us write job.applications.all() later
    # to get every application submitted for a specific job.

    applicant = models.ForeignKey(User, on_delete=models.CASCADE)
    # ForeignKey to User — one user (job seeker) can apply to MANY jobs.
    # This links the application to the person who submitted it.
    # If the user account is deleted, their applications are deleted too.

    resume = models.FileField(upload_to='resumes/')
    # FileField lets users upload any file — in this case a CV/resume (PDF, Word etc).
    # Unlike ImageField which only accepts images, FileField accepts any file type.
    # "upload_to='resumes/'" means uploaded files are saved in a folder called resumes.

    cover_letter = models.TextField()
    # Long text where the applicant writes why they want the job.

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    # Short text with restricted choices — only the 4 statuses above are allowed.
    # "default='pending'" means every new application starts as pending automatically.
    # The employer will later change this to reviewed, accepted, or rejected.

    applied_at = models.DateTimeField(auto_now_add=True)
    # Automatically records the exact date and time the application was submitted.

    def __str__(self):
        return f"{self.applicant.username} applied for {self.job.title}"
        # self.applicant.username = the username of the person who applied e.g "john_doe"
        # self.job.title = the title of the job they applied for e.g "UI Designer"
        # Returns something like: "john_doe applied for UI Designer"
        # This is what shows in the admin panel for each application.