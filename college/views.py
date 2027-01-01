from django.contrib import messages
from django.core.cache import cache
from django.core.paginator import Paginator
from django.db.models import Prefetch
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EnquiryForm
from .models import Album, Department, Download, Event, Faculty, Notice, Program

ENQUIRIES_PER_HOUR = 5


def home(request):
    return render(request, "college/home.html", {
        "notices": Notice.objects.live()[:6],
        "programs": Program.objects.all(),
        "albums": Album.objects.prefetch_related("photos")[:3],
    })


def about(request):
    return render(request, "college/about.html")


def academics(request):
    return render(request, "college/academics.html", {
        "programs": Program.objects.all(),
        "timetables": Download.objects.filter(kind=Download.Kind.TIMETABLE),
    })


def faculty(request):
    query = request.GET.get("q", "").strip()
    department_id = request.GET.get("department", "").strip()
    members = Faculty.objects.all()
    if query:
        members = members.filter(name__icontains=query)
    departments = Department.objects.prefetch_related(Prefetch("members", queryset=members))
    if department_id.isdigit():
        departments = departments.filter(pk=int(department_id))
    if query:
        departments = departments.filter(members__name__icontains=query).distinct()
    return render(request, "college/faculty.html", {
        "departments": departments,
        "all_departments": Department.objects.all(),
        "query": query,
        "department_id": department_id,
    })


def notices(request):
    items = Notice.objects.live()
    category = request.GET.get("category", "")
    if category in Notice.Category.values:
        items = items.filter(category=category)
    page = Paginator(items, 10).get_page(request.GET.get("page"))
    return render(request, "college/notices.html", {
        "page": page, "category": category, "categories": Notice.Category.choices,
    })


def notice_detail(request, pk):
    notice = get_object_or_404(Notice.objects.live(), pk=pk)
    return render(request, "college/notice_detail.html", {"notice": notice})


def events(request):
    return render(request, "college/events.html", {"events": Event.objects.all()[:50]})


def results(request):
    files = Download.objects.filter(kind=Download.Kind.RESULT)
    return render(request, "college/results.html", {"files": files})


def downloads(request):
    files = Download.objects.exclude(kind=Download.Kind.RESULT)
    return render(request, "college/downloads.html", {"files": files})


def gallery(request):
    albums = Album.objects.prefetch_related("photos")
    return render(request, "college/gallery.html", {"albums": albums})


def album(request, pk):
    item = get_object_or_404(Album, pk=pk)
    return render(request, "college/album.html", {"album": item})


def page_not_found(request, exception):
    return render(request, "college/404.html", status=404)


def server_error(request):
    return render(request, "college/500.html", status=500)


def contact(request):
    form = EnquiryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        # Per-process limit. Behind Nginx, also set limit_req (see docs/DEPLOY.md).
        ip = request.META.get("HTTP_X_REAL_IP") or request.META.get("REMOTE_ADDR", "")
        key = f"enquiry:{ip}"
        cache.add(key, 0, 3600)
        if cache.incr(key) > ENQUIRIES_PER_HOUR:
            messages.error(request, "Too many messages. Please try again later.")
        else:
            form.save()
            messages.success(request, "Your message has been sent.")
        return redirect("contact")
    return render(request, "college/contact.html", {"form": form})
