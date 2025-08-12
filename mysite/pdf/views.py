from django.shortcuts import render
from .models import Profile
import pdfkit
from django.http import HttpResponse
from django.template import loader
import io

# Create your views here.

def resume(request):
    if request.method == "POST":
        name = request.POST.get("name", "")
        email = request.POST.get("email", "")
        phone = request.POST.get("phone", "")
        work_experience = request.POST.get("work_experiences", "")
        summary = request.POST.get("summary", "")
        skills = request.POST.get("skills", "")
        education  = request.POST.get("education", "")
        profile = Profile(name=name, email=email, phone=phone, work_experience=work_experience, skills=skills,education=education)
        profile.save()
    return render(request, 'pdf/resume.html')


def get_resume(request, id):
    user_profile = Profile.objects.get(id=id)
    template = loader.get_template("pdf/get-resume.html")
    html = template.render({"user_profile":user_profile})
    options = {
        "page-size": "Letter",
        "encoding": "UTF-8",
    }
    pdf = pdfkit.from_string(html, False, options)
    response = HttpResponse(pdf,content_type="application/pdf")
    response["Content-Disposition"] = "attachment"
    filename = "resume.pdf"
    return response


def all_cvs(request):
    profiles = Profile.objects.all()
    return render(request,"pdf/all-cvs.html", {"profiles":profiles})

