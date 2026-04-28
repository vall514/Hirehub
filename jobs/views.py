from django.shortcuts import render
# "render" is Django's tool for combining a template (HTML file)
# with data and returning it as a webpage to the user.

from .models import Job
# Importing our Job model so we can fetch jobs from the database.


def job_list(request):
    # This is a VIEW — a Python function that handles a web request and returns a response.
    # "request" is the incoming request from the user's browser.
    # Every view takes "request" as its first argument — always.

    jobs = Job.objects.filter(is_active=True).order_by('-created_at')
    # Job.objects — this is Django's way of talking to the database for the Job table.
    # .filter(is_active=True) — only fetch jobs that are active (not closed).
    # .order_by('-created_at') — sort by newest first. The minus sign means descending.
    # This is called a QUERYSET — a list of database results you can work with.

    context = {
        'jobs': jobs
    }
    # context is a Python dictionary — it's how you PASS DATA from your view to your template.
    # The key 'jobs' is the name you'll use inside the HTML to access this data.

    return render(request, 'jobs/job_list.html', context)
    # render() takes 3 things:
    # 1. request — the original request object
    # 2. 'jobs/job_list.html' — the template file to use
    # 3. context — the data to pass to that template