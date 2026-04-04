from django.shortcuts import render
from .models import Profile


def profile_view(request):
    profile = None
    if request.user.is_authenticated:
        profile = Profile.objects.get(user=request.user)
    return render(request, "users/profile.html", {"profile": profile})
