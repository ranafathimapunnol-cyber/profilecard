from django.shortcuts import render
from .models import Profile


def profile_view(request):
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    return render(request, 'users/profile.html', {
        'profile': profile
    })
