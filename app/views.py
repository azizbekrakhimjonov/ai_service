from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Chat_history
from .serializers import ChatHistorySerializer
from .service import ai_chat_service

class ChatAPIView(APIView):
    def post(self, request):
        user_id = request.data.get('user_id')
        prompt = request.data.get('prompt')

        if not user_id or not prompt:
            return Response({"error": "user_id and prompt are required."}, status=status.HTTP_400_BAD_REQUEST)

        # AI model bilan muloqot qilish
        ai_response = ai_chat_service(prompt)

        # Chat tarixini saqlash
        chat_entry = Chat_history(user_id=user_id, prompt=prompt, response=ai_response)
        chat_entry.save()

        serializer = ChatHistorySerializer(chat_entry)

        return Response(serializer.data, status=status.HTTP_201_CREATED)

