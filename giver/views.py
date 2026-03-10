from django.shortcuts import render, redirect
from .models import Portfolio, Opportunity, Employer

# Create your views here.
from .scraper import scrape_opportunities
from .recommender import recommend


def home(request):

    opportunities = None

    if request.method == "POST":

        interest = request.POST.get("interest")

        data = scrape_opportunities()

        opportunities = recommend(interest, data)

    return render(request, "index.html", {"opportunities": opportunities})








def dashboard(request):

    opportunities = Opportunity.objects.all()

    return render(request, "dashboard.html", {
        "opportunities": opportunities
    })


def create_portfolio(request):

    if request.method == "POST":

        name = request.POST.get("name")
        bio = request.POST.get("bio")
        skills = request.POST.get("skills")
        projects = request.POST.get("projects")
        education = request.POST.get("education")
        experience = request.POST.get("experience")
        github = request.POST.get("github")
        linkedin = request.POST.get("linkedin")
        website = request.POST.get("website")

        image = request.FILES.get("profile_image")

        portfolio = Portfolio.objects.create(
            name=name,
            bio=bio,
            skills=skills,
            projects=projects,
            education=education,
            experience=experience,
            github=github,
            linkedin=linkedin,
            website=website,
            profile_image=image
        )

        return redirect("portfolio_result", portfolio.id)

    return render(request, "portfolio_form.html")


def portfolio_result(request, pk):

    portfolio = Portfolio.objects.get(id=pk)

    skills = portfolio.skills.split(",")

    return render(request, "portfolio_result.html", {
        "portfolio": portfolio,
        "skills": skills
    })


def send_to_employers(request, pk):

    portfolio = Portfolio.objects.get(id=pk)

    skills = portfolio.skills.lower()

    employers = Employer.objects.all()

    matched_employers = []

    for employer in employers:
        if employer.skills_needed.lower() in skills:
            matched_employers.append(employer)

    return render(request, "employers.html", {
        "portfolio": portfolio,
        "employers": matched_employers
    })
