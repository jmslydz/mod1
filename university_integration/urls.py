from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

def home(request):
    return HttpResponse('''
    <h1>University Integration Platform</h1>
    <p>Available Endpoints:</p>
    <ul>
        <li>/api/students/ - Student API</li>
        <li>/api/library/ - Library API</li>
        <li>/api/payments/ - Payment API</li>
        <li>/api/hub/student-info/?student_id=xxx - Get student info</li>
        <li>/api/hub/route/?service=student - Message routing</li>
    </ul>
    ''')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/students/', include('student_app.urls')),
    path('api/library/', include('library_app.urls')),
    path('api/payments/', include('payment_app.urls')),
    path('api/hub/', include('integration_hub.urls')),
    path('', home, name='home'),
]
