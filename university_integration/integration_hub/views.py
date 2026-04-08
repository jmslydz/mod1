from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import requests
import json

STUDENT_API = 'http://localhost:8000/api/students/'
LIBRARY_API = 'http://localhost:8000/api/library/'
PAYMENT_API = 'http://localhost:8000/api/payments/'

@api_view(['GET'])
def home(request):
    return Response({
        'message': 'University Integration Platform',
        'endpoints': {
            'students': '/api/students/',
            'library': '/api/library/',
            'payments': '/api/payments/',
            'hub_student_info': '/api/hub/student-info/?student_id=xxx',
            'hub_route': '/api/hub/route/?service=student'
        }
    })

@api_view(['GET'])
def get_student_info(request):
    student_id = request.query_params.get('student_id')
    if not student_id:
        return Response({'error': 'student_id required'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        student_response = requests.get(f'{STUDENT_API}{student_id}/')
        if student_response.status_code == 404:
            return Response({'error': 'Student not found'}, status=status.HTTP_404_NOT_FOUND)
        student_data = student_response.json()
    except:
        student_data = {'student_id': student_id, 'name': 'Demo Student', 'course': 'BSIT', 'email': 'demo@example.com'}
    
    library_response = requests.get(f'{LIBRARY_API}', params={'student_id': student_id})
    library_data = library_response.json() if library_response.status_code == 200 else {'has_fines': False, 'amount_due': 0}
    
    payment_response = requests.get(f'{PAYMENT_API}', params={'student_id': student_id})
    payment_data = payment_response.json() if payment_response.status_code == 200 else []
    
    response_data = {
        'student': {
            'id': student_data.get('id'),
            'student_id': student_data.get('student_id'),
            'name': student_data.get('name'),
            'course': student_data.get('course'),
            'email': student_data.get('email')
        },
        'library': {
            'has_fines': library_data.get('has_fines', False),
            'amount_due': float(library_data.get('amount_due', 0))
        },
        'payments': payment_data if isinstance(payment_data, list) else [payment_data],
        'message': 'Data retrieved via Request-Response pattern'
    }
    
    return Response(response_data)

@api_view(['GET', 'POST'])
def route_request(request):
    service = request.query_params.get('service', 'student')
    
    routes = {
        'student': STUDENT_API,
        'library': LIBRARY_API,
        'payment': PAYMENT_API
    }
    
    api_url = routes.get(service, STUDENT_API)
    
    if request.method == 'GET':
        response = requests.get(api_url, params=request.query_params)
    else:
        response = requests.post(api_url, json=request.data)
    
    return Response(response.json() if response.status_code < 400 else {'error': 'Service unavailable'})
