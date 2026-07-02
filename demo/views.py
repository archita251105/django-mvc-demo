from django.shortcuts import render

def home(request):
    return render(request, 'demo/home.html')

def submit_form(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        return render(request, 'demo/response.html', {
            'name': name,
            'email': email,
            'message': message
        })

    return render(request, 'demo/home.html')