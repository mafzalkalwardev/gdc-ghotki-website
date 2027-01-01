from .models import CollegeProfile


def college_profile(request):
    return {"college": CollegeProfile.objects.filter(pk=1).first()}
