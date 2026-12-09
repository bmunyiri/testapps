from django.shortcuts import render

# Create your views here.
def about(request):
    context = {
        'name': 'Alice',
        'age': 30,
        'content': 'Welcome to the about page.'
    }
    return render(request, 'pages/about.html', context) 
