from django.shortcuts import render

# Create your views here.
# chatbot/views.py
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializer import ChatSerializer
from .engine import chatbot_reply

@api_view(['POST'])
def chat(request):
    serializer = ChatSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    user_message = serializer.validated_data['message']
    reply = chatbot_reply(user_message)

    return Response({"reply": reply})
