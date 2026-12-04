import os
from django.http import JsonResponse
from django.shortcuts import render
from .course import course_total

def release():
    return {'version': '1.0.0', 'commit': os.environ.get('BUILD_COMMIT', 'local-uncommitted'), 'build': os.environ.get('BUILD_ID', 'local')}

def home(request):
    total, error = None, ''
    if 'seats' in request.GET:
        try:
            total = course_total(int(request.GET['seats']), 5000)
        except (ValueError, TypeError):
            error = 'Choose a whole number from 1 to 100.'
    return render(request, 'lab/index.html', {'release': release(), 'total': total, 'error': error})

def health(request):
    return JsonResponse({'status': 'ok'})

def version(request):
    response = JsonResponse(release())
    response['Cache-Control'] = 'no-store'
    return response
