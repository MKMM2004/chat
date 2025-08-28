from django.shortcuts import render
from django.http import JsonResponse
from .forms import ChatForm
from .services.openai_client import get_chat_response

def index(request):
    form = ChatForm()
    return render(request, 'chat/index.html', {'form': form})

def chat_api(request):
    if request.method == 'POST':
        user_message = request.POST.get('message')
        response_message = get_chat_response(user_message)
        return JsonResponse({'response': response_message})
    return JsonResponse({'error': 'Invalid request'}, status=400)